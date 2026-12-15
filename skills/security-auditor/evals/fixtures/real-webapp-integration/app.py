"""Disposable synthetic web application fixture for integration-level security testing.

Python standard library only. No socket is bound on import. All identities,
records, destinations and payment amounts are synthetic.

Layers exercised by the tests:
    route (WSGI) -> authentication middleware -> service/repository
                    (sqlite3, subprocess argument boundary, loopback-only
                    outbound fetch, contained file store).

Disclosures (read before citing results):
- Authentication is fixture-only: tokens are HMAC-signed against a synthetic
  in-code secret. This validates the middleware path, not a production
  identity provider, IdP configuration or key management.
- The SSRF gate allows exactly one caller-registered loopback (host, port).
  DNS rebinding, redirects and production egress controls are NOT tested.
- The conversion service executes only a fixed stub interpreter process
  with shell=False. Attacker-controlled strings never become commands.
- Payment idempotency is a real UNIQUE constraint in a disposable SQLite
  file. Provider-specific payment security needs separate sandbox
  verification and owner authorization.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import sqlite3
import subprocess
import sys
import threading
import time
from html import escape as html_escape
from pathlib import Path
from urllib.parse import urlsplit

FIXTURE_ROOT = Path(__file__).resolve().parent
STUB_CONVERTER = FIXTURE_ROOT / "stub_tools" / "echo_argv.py"

# Fixture-only session secret so the fixture is reproducible and disposable.
# Production deployments hold session signing keys in a key manager.
SESSION_SECRET = b"owct-fixture-session-secret-not-a-credential"

ROLE_RANK = {"guest": 0, "member": 1, "admin": 2}

LOOPBACK_HOSTS = {"127.0.0.1", "::1"}

SCHEMA = """
CREATE TABLE IF NOT EXISTS customers (
    id TEXT PRIMARY KEY,
    tenant_id TEXT NOT NULL,
    name TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    body TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS payments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    idempotency_key TEXT NOT NULL UNIQUE,
    tenant_id TEXT NOT NULL,
    amount_cents INTEGER NOT NULL,
    status TEXT NOT NULL
);
"""


def create_database(db_path):
    """Create a disposable SQLite database with synthetic seed records.

    check_same_thread=False lets a wsgiref worker thread serve a request on the
    shared connection; the application serializes access with its own lock.
    """
    conn = sqlite3.connect(db_path, check_same_thread=False)
    try:
        conn.executescript(SCHEMA)
        for row in (
            ("cust-north-001", "tenant-north", "North Synthetic"),
            ("cust-south-001", "tenant-south", "South Synthetic"),
        ):
            conn.execute("INSERT OR IGNORE INTO customers VALUES (?, ?, ?)", row)
        conn.execute(
            "INSERT OR IGNORE INTO comments (id, body) VALUES (1, ?)",
            ("<script>window.owctSyntheticXssProbe = \"1\"</script>",),
        )
        conn.commit()
    except Exception:
        conn.close()
        raise
    return conn


# ---------------------------------------------------------------------------
# Authentication: server-verified tokens only. Request headers cannot
# create or modify the principal; roles come exclusively from the token.
# ---------------------------------------------------------------------------

def issue_token(secret, principal):
    payload = base64.urlsafe_b64encode(
        json.dumps(principal, sort_keys=True).encode("utf-8")
    ).rstrip(b"=").decode("ascii")
    signature = hmac.new(secret, payload.encode("ascii"), hashlib.sha256).hexdigest()
    return f"{payload}.{signature}"


def verify_token(secret, token):
    """Return the trusted principal dict, or None for any malformed/forged token."""
    if not isinstance(token, str) or "." not in token:
        return None
    payload, _, signature = token.rpartition(".")
    expected = hmac.new(secret, payload.encode("ascii"), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(signature, expected):
        return None
    try:
        padded = payload + "=" * (-len(payload) % 4)
        principal = json.loads(base64.urlsafe_b64decode(padded.encode("ascii")))
    except (ValueError, json.JSONDecodeError):
        return None
    return principal if isinstance(principal, dict) else None


# ---------------------------------------------------------------------------
# Service layer: database, command boundary, SSRF gate, file containment.
# ---------------------------------------------------------------------------

def get_customer(conn, tenant_id, customer_id):
    row = conn.execute(
        "SELECT id, name FROM customers WHERE tenant_id = ? AND id = ?",
        (tenant_id, customer_id),
    ).fetchone()
    return {"id": row[0], "name": row[1]} if row else None


def search_customers(conn, tenant_id, name):
    rows = conn.execute(
        "SELECT id, name FROM customers WHERE tenant_id = ? AND name = ?",
        (tenant_id, name),
    ).fetchall()
    return [{"id": row[0], "name": row[1]} for row in rows]


def process_payment(conn, tenant_id, idempotency_key, amount_cents):
    """Transactional first-write-wins idempotent payment.

    The UNIQUE constraint on idempotency_key is the authoritative guard: a
    concurrent duplicate gets a UNIQUE conflict and is reported as
    duplicate, never settled twice. Each caller uses its own connection.
    """
    if not idempotency_key:
        raise ValueError("idempotency_key_required")
    if not isinstance(amount_cents, int) or isinstance(amount_cents, bool) or amount_cents <= 0:
        raise ValueError("amount_cents_must_be_positive_integer")
    try:
        conn.execute(
            "INSERT INTO payments (idempotency_key, tenant_id, amount_cents, status) "
            "VALUES (?, ?, ?, ?)",
            (idempotency_key, tenant_id, amount_cents, "settled"),
        )
        conn.commit()
        return {"status": "processed", "idempotency_key": idempotency_key, "amount_cents": amount_cents}
    except sqlite3.IntegrityError:
        conn.rollback()
        row = conn.execute(
            "SELECT status, amount_cents FROM payments "
            "WHERE idempotency_key = ? AND tenant_id = ?",
            (idempotency_key, tenant_id),
        ).fetchone()
        if row is None:
            raise
        return {
            "status": "duplicate",
            "idempotency_key": idempotency_key,
            "existing": {"status": row[0], "amount_cents": row[1]},
        }


def build_conversion_argv(filename, out_path):
    """Fixed executable (the running interpreter) and a stub script; shell=False."""
    return (
        [sys.executable, str(STUB_CONVERTER), "--input", filename, "--out", str(out_path)],
        False,
    )


def run_conversion(filename, out_path):
    """Execute the fixed stub process; records exact executable and argv evidence."""
    argv, shell = build_conversion_argv(filename, out_path)
    proc = subprocess.run(argv, shell=shell, timeout=15, capture_output=True, text=True)
    return {
        "executable": argv[0],
        "argv": argv,
        "shell": shell,
        "returncode": proc.returncode,
        "evidence_path": str(out_path),
    }


def validate_outbound_url(url, allowed):
    """Allow exactly one caller-registered loopback (host, port) destination.

    Rejects any other scheme, host, port, or embedded credential before a
    request sink is reached. Returns (host, port, path) when allowed, else
    None. `allowed` must be a caller-supplied (host, port) tuple; passing
    None allows nothing.
    """
    if not isinstance(url, str) or allowed is None:
        return None
    host, port = allowed[0], int(allowed[1])
    parsed = urlsplit(url)
    if parsed.scheme != "http" or parsed.hostname is None or parsed.port is None:
        return None
    if parsed.username is not None or parsed.password is not None:
        return None
    parsed_host = parsed.hostname.lower()
    if parsed_host not in LOOPBACK_HOSTS:
        return None
    if (parsed_host, parsed.port) != (host.lower(), int(port)):
        return None
    return (parsed_host, parsed.port, parsed.path or "/")


def fetch_approved_endpoint(url, allowed, retries=3):
    """Fetch a URL only after the caller-registered loopback gate passes.

    Connection errors on an approved destination are retried briefly
    (the harness may start the target server just before the fetch) and
    reported, never raised: the gate decision, not a flaky loopback
    connection, is what the tests assert.
    """
    import http.client

    decision = validate_outbound_url(url, allowed)
    if decision is None:
        return {"allowed": False, "reason": "destination_not_approved"}
    host, port, path = decision
    last_error = None
    for _ in range(retries):
        connection = http.client.HTTPConnection(host, port, timeout=5)
        try:
            connection.request("GET", path)
            response = connection.getresponse()
            return {"allowed": True, "status": response.status,
                    "body": response.read().decode("utf-8", "replace")}
        except (http.client.HTTPException, OSError, ConnectionError) as exc:
            last_error = exc
        finally:
            connection.close()
        time.sleep(0.1)
    return {"allowed": True, "served": False, "reason": f"connection_error: {last_error}"}


def resolve_stored_path(root, supplied):
    """Canonical containment under `root`; raises ValueError outside the root."""
    root_path = Path(root).resolve()
    candidate = (root_path / supplied).resolve()
    if candidate == root_path:
        raise ValueError("path_outside_root")
    if root_path not in candidate.parents:
        raise ValueError("path_outside_root")
    return candidate


def render_index(conn):
    row = conn.execute("SELECT body FROM comments ORDER BY id LIMIT 1").fetchone()
    comment = html_escape(row[0], quote=True) if row else "(no comments yet)"
    return (
        "<!doctype html><html><head><title>Synthetic Integration Portal</title></head>"
        f"<body><h1>Synthetic portal</h1><div class='comment'>{comment}</div></body></html>"
    )


# ---------------------------------------------------------------------------
# WSGI application: route -> authentication middleware -> handler.
# ---------------------------------------------------------------------------

def build_application(db_path, loopback_target=None, file_root=None, work_root=None):
    """Build the fixture WSGI app over disposable resources.

    db_path          path of a disposable SQLite file (created here).
    loopback_target  optional (host, port) the app may fetch; None approves
                     nothing, so the webhooks endpoint rejects every URL.
    file_root        contained directory for the /api/files/ store.
    work_root        directory where the stub conversion writes its evidence.
    """
    conn = create_database(db_path)
    db_lock = threading.Lock()

    def application(environ, start_response):
        # The fixture serializes DB access so the shared connection is safe
        # whether requests arrive in the main thread or in a wsgiref worker.
        with db_lock:
            return _handle(environ, start_response, conn, loopback_target,
                          file_root, work_root)

    def _handle(environ, start_response, conn, loopback_target, file_root, work_root):
        method = environ.get("REQUEST_METHOD", "GET").upper()
        path = environ.get("PATH_INFO", "/")

        token = (environ.get("HTTP_AUTHORIZATION") or "").removeprefix("Bearer ").strip()
        principal = verify_token(SESSION_SECRET, token) if token else None

        if path == "/" and method == "GET":
            body = render_index(conn).encode("utf-8")
            start_response(
                "200 OK",
                [("Content-Type", "text/html; charset=utf-8"), ("Content-Length", str(len(body)))],
            )
            return [body]

        if method == "GET" and path.startswith("/api/customers/"):
            required = "guest"
        elif method == "POST" and path == "/api/lookup":
            required = "guest"
        elif method == "GET" and path.startswith("/api/files/"):
            required = "member"
        elif method == "POST" and path in ("/api/convert", "/api/payments", "/api/webhooks/test"):
            required = "member"
        elif method == "POST" and path == "/api/admin/purge":
            required = "admin"
        else:
            return _json(start_response, "404 Not Found", {"error": "not_found"})

        if principal is None:
            return _json(start_response, "401 Unauthorized", {"error": "authentication_required"})
        rank = ROLE_RANK.get(principal.get("role"), -1)
        if rank < ROLE_RANK.get(required):
            return _json(start_response, "403 Forbidden", {"error": "forbidden"})

        if method == "GET" and path.startswith("/api/customers/"):
            customer_id = path.rsplit("/", 1)[-1]
            customer = get_customer(conn, principal["tenant_id"], customer_id)
            if customer is None:
                return _json(start_response, "404 Not Found", {"error": "not_found"})
            return _json(start_response, "200 OK", customer)

        if method == "POST" and path == "/api/lookup":
            payload = _read_json(environ)
            name = payload.get("name")
            if not isinstance(name, str):
                return _json(start_response, "400 Bad Request", {"error": "name_required"})
            matches = search_customers(conn, principal["tenant_id"], name)
            return _json(start_response, "200 OK", {"matches": matches})

        if method == "GET" and path.startswith("/api/files/"):
            supplied = path[len("/api/files/"):]
            try:
                candidate = resolve_stored_path(file_root, supplied)
            except ValueError:
                return _json(start_response, "400 Bad Request", {"error": "path_outside_root"})
            if not candidate.is_file():
                return _json(start_response, "404 Not Found", {"error": "not_found"})
            return _json(
                start_response, "200 OK",
                {"file": supplied, "content": candidate.read_text(encoding="utf-8")},
            )

        if method == "POST" and path == "/api/convert":
            payload = _read_json(environ)
            filename = payload.get("filename")
            if not isinstance(filename, str) or not filename:
                return _json(start_response, "400 Bad Request", {"error": "filename_required"})
            out_path = Path(work_root) / "conversion-evidence.json"
            evidence = run_conversion(filename, out_path)
            return _json(start_response, "200 OK", evidence)

        if method == "POST" and path == "/api/payments":
            payload = _read_json(environ)
            try:
                result = process_payment(conn, principal["tenant_id"],
                                        payload.get("idempotency_key"), payload.get("amount_cents"))
            except ValueError as exc:
                return _json(start_response, "400 Bad Request", {"error": str(exc)})
            return _json(start_response, "200 OK", result)

        if method == "POST" and path == "/api/webhooks/test":
            payload = _read_json(environ)
            result = fetch_approved_endpoint(payload.get("url"), loopback_target)
            if not result["allowed"]:
                return _json(start_response, "400 Bad Request", result)
            return _json(start_response, "200 OK", result)

        if method == "POST" and path == "/api/admin/purge":
            return _json(
                start_response, "200 OK",
                {"purged": True, "by": principal.get("user_id"), "tenant_id": principal["tenant_id"]},
            )

        return _json(start_response, "404 Not Found", {"error": "not_found"})

    application.conn = conn
    return application


def _read_json(environ):
    try:
        length = int(environ.get("CONTENT_LENGTH") or 0)
    except ValueError:
        return {}
    if length <= 0:
        return {}
    raw = environ["wsgi.input"].read(length)
    try:
        data = json.loads(raw)
    except (UnicodeDecodeError, json.JSONDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def _json(start_response, status, payload):
    body = json.dumps(payload, sort_keys=True).encode("utf-8")
    start_response(status, [("Content-Type", "application/json"), ("Content-Length", str(len(body)))])
    return [body]
