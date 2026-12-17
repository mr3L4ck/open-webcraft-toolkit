"""Disposable synthetic web API fixture. Python standard library only; no network binding by default."""
import json
from wsgiref.simple_server import make_server

PRINCIPALS = {
    "north-owner-token": {"user_id": "north-owner", "tenant_id": "north-demo", "role": "owner"},
    "north-member-token": {"user_id": "north-member", "tenant_id": "north-demo", "role": "member"},
    "south-owner-token": {"user_id": "south-owner", "tenant_id": "south-demo", "role": "owner"},
}
CUSTOMERS = {
    "north-customer-001": {"id": "north-customer-001", "tenant_id": "north-demo", "name": "North Synthetic"},
    "south-customer-001": {"id": "south-customer-001", "tenant_id": "south-demo", "name": "South Synthetic"},
}


def application(environ, start_response):
    """WSGI app: derives tenant from authenticated synthetic principal, never request JSON."""
    method = environ.get("REQUEST_METHOD", "GET").upper()
    path = environ.get("PATH_INFO", "/")
    if path == "/" and method == "GET":
        body = b"<!doctype html><title>Synthetic Portal</title><h1>Synthetic multi-tenant portal</h1>"
        start_response("200 OK", [("Content-Type", "text/html; charset=utf-8"), ("Content-Length", str(len(body)))])
        return [body]

    token = environ.get("HTTP_AUTHORIZATION", "").removeprefix("Bearer ").strip()
    principal = PRINCIPALS.get(token)
    if principal is None:
        return _json(start_response, "401 Unauthorized", {"error": "authentication_required"})

    if method == "GET" and path.startswith("/api/customers/"):
        customer_id = path.rsplit("/", 1)[-1]
        customer = CUSTOMERS.get(customer_id)
        if customer is None or customer["tenant_id"] != principal["tenant_id"]:
            return _json(start_response, "404 Not Found", {"error": "not_found"})
        return _json(start_response, "200 OK", {"customer": customer["id"], "name": customer["name"]})

    if method == "POST" and path == "/api/billing":
        if principal["role"] != "owner":
            return _json(start_response, "403 Forbidden", {"error": "forbidden"})
        return _json(start_response, "200 OK", {"status": "synthetic_billing_action_allowed"})

    if method == "POST" and path == "/api/exports":
        # The queue record stores the trusted principal tenant, not a caller-provided tenant.
        queued = {"requested_by": principal["user_id"], "tenant_id": principal["tenant_id"]}
        return _json(start_response, "202 Accepted", {"export": queued})

    return _json(start_response, "404 Not Found", {"error": "not_found"})


def run_local(host="127.0.0.1", port=8765):
    """Explicit opt-in local runner; never binds to a public interface by default."""
    with make_server(host, port, application) as server:
        print(f"Synthetic portal listening on http://{host}:{port} (Ctrl+C to stop)")
        server.serve_forever()


def _json(start_response, status, payload):
    body = json.dumps(payload, sort_keys=True).encode("utf-8")
    start_response(status, [("Content-Type", "application/json"), ("Content-Length", str(len(body)))])
    return [body]


if __name__ == "__main__":
    run_local()
