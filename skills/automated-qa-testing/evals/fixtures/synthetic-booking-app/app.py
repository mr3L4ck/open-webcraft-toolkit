#!/usr/bin/env python3
"""Disposable loopback-only booking app for Automated QA Testing."""
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import argparse
import ipaddress
import json
import re
import threading
from urllib.parse import urlparse

IDENTITIES = {
    "demo-tenant-a-owner": {"tenant": "tenant-a", "role": "owner"},
    "demo-tenant-b-owner": {"tenant": "tenant-b", "role": "owner"},
}

HTML = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Synthetic Booking QA Fixture</title></head><body><main>
<h1>Synthetic booking workspace</h1><p>This local demo uses fictional identities and in-memory data only.</p>
<label for="identity">Demo identity</label><select id="identity">
<option value="demo-tenant-a-owner">Tenant A owner</option>
<option value="demo-tenant-b-owner">Tenant B owner</option></select>
<form id="booking-form"><label for="title">Booking title</label>
<input id="title" name="title" maxlength="120" required>
<label for="booking-date">Booking date</label><input id="booking-date" name="date" type="date" required>
<button type="submit">Create booking</button></form>
<p id="status" role="status" aria-live="polite"></p><h2>Your bookings</h2><ul id="bookings"></ul>
</main><script>
const identity=document.getElementById("identity"),form=document.getElementById("booking-form");
const status=document.getElementById("status"),list=document.getElementById("bookings");let sequence=0;
function headers(){return {"Authorization":"Bearer "+identity.value};}
async function load(){const r=await fetch("/api/bookings",{headers:headers()});const d=await r.json();
list.replaceChildren();if(!r.ok){status.textContent=d.error||"Unable to load bookings";return;}
for(const b of d.bookings){const li=document.createElement("li");li.textContent=b.title+" — "+b.date;list.appendChild(li);}
status.textContent=d.bookings.length+" booking(s)";}
identity.addEventListener("change",load);form.addEventListener("submit",async event=>{event.preventDefault();status.textContent="Saving…";
const body={title:document.getElementById("title").value,date:document.getElementById("booking-date").value};
const r=await fetch("/api/bookings",{method:"POST",headers:{...headers(),"Content-Type":"application/json",
"Idempotency-Key":"browser-submit-"+(++sequence)},body:JSON.stringify(body)});const d=await r.json();
status.textContent=r.ok?"Booking created":(d.error||"Booking failed");if(r.ok){form.reset();await load();}});load();
</script></body></html>"""

class MemoryStore:
    def __init__(self):
        self.lock = threading.RLock()
        self.records = {}
        self.idempotency = {}
        self.counter = 0

class BookingHandler(BaseHTTPRequestHandler):
    server_version = "SyntheticBookingFixture/1.0"
    def log_message(self, format_string, *args):
        return  # Do not log authorization headers or request data.
    def _json(self, status, payload):
        raw = json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)
    def _identity(self):
        header = self.headers.get("Authorization", "")
        return IDENTITIES.get(header[7:]) if header.startswith("Bearer ") else None
    def _body(self):
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length < 0 or length > 8192: return None
            value = json.loads(self.rfile.read(length).decode("utf-8"))
        except (ValueError, UnicodeDecodeError, json.JSONDecodeError):
            return None
        return value if isinstance(value, dict) else None
    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/":
            raw = HTML.encode("utf-8")
            self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(raw))); self.send_header("Cache-Control", "no-store")
            self.end_headers(); self.wfile.write(raw); return
        if path == "/api/health":
            self._json(200, {"status": "ok", "fixture": "synthetic"}); return
        if path == "/api/bookings":
            identity = self._identity()
            if identity is None: self._json(401, {"error": "authentication_required"}); return
            with self.server.store.lock:
                rows = [dict(row) for row in self.server.store.records.values() if row["tenant"] == identity["tenant"]]
            self._json(200, {"bookings": rows}); return
        match = re.fullmatch(r"/api/bookings/(bk-[0-9]{4,})", path)
        if match:
            identity = self._identity()
            if identity is None: self._json(401, {"error": "authentication_required"}); return
            with self.server.store.lock:
                row = self.server.store.records.get(match.group(1))
                if row is None or row["tenant"] != identity["tenant"]:
                    self._json(404, {"error": "not_found"}); return
                result = dict(row)
            self._json(200, {"booking": result}); return
        self._json(404, {"error": "not_found"})
    def do_POST(self):
        if urlparse(self.path).path != "/api/bookings": self._json(404, {"error": "not_found"}); return
        identity = self._identity()
        if identity is None: self._json(401, {"error": "authentication_required"}); return
        body = self._body()
        if body is None: self._json(400, {"error": "invalid_json"}); return
        title, day = body.get("title"), body.get("date")
        if not isinstance(title, str) or not title.strip() or len(title.strip()) > 120:
            self._json(422, {"error": "invalid_title"}); return
        if not isinstance(day, str): self._json(422, {"error": "invalid_date"}); return
        try: date.fromisoformat(day)
        except ValueError: self._json(422, {"error": "invalid_date"}); return
        key = self.headers.get("Idempotency-Key", "").strip()
        if not key or len(key) > 128: self._json(400, {"error": "idempotency_key_required"}); return
        payload = {"title": title.strip(), "date": day}
        scope_key = (identity["tenant"], key)
        with self.server.store.lock:
            prior = self.server.store.idempotency.get(scope_key)
            if prior:
                old_payload, old_id = prior
                if old_payload != payload: self._json(409, {"error": "idempotency_key_payload_conflict"}); return
                self._json(200, {"booking": dict(self.server.store.records[old_id]), "replayed": True}); return
            self.server.store.counter += 1
            booking_id = "bk-{0:04d}".format(self.server.store.counter)
            record = {"id": booking_id, "tenant": identity["tenant"], "created_by_role": identity["role"],
                      **payload, "status": "confirmed"}
            self.server.store.records[booking_id] = record
            self.server.store.idempotency[scope_key] = (payload, booking_id)
        self._json(201, {"booking": record, "replayed": False})

def create_server(host="127.0.0.1", port=0):
    try: address = ipaddress.ip_address(host)
    except ValueError as exc: raise ValueError("host must be a literal loopback IP address") from exc
    if not address.is_loopback: raise ValueError("fixture server must bind to loopback only")
    if not isinstance(port, int) or not 0 <= port <= 65535: raise ValueError("invalid port")
    server = ThreadingHTTPServer((host, port), BookingHandler)
    server.daemon_threads = True
    server.store = MemoryStore()
    return server

def main():
    parser = argparse.ArgumentParser(description="Disposable loopback-only booking fixture.")
    parser.add_argument("--host", default="127.0.0.1", help="loopback IP only")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    server = create_server(args.host, args.port)
    print("Synthetic booking fixture: http://{}:{}/".format(*server.server_address), flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()

if __name__ == "__main__": main()
