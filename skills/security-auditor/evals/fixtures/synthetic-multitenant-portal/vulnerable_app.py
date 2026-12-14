"""Intentionally vulnerable, disposable BOLA teaching fixture.

Never deploy this module. It binds no socket on import and uses synthetic data only.
"""
import json

PRINCIPALS = {
    "north-owner-token": {"user_id": "north-owner", "tenant_id": "north-demo", "role": "owner"},
    "north-member-token": {"user_id": "north-member", "tenant_id": "north-demo", "role": "member"},
    "south-owner-token": {"user_id": "south-owner", "tenant_id": "south-demo", "role": "owner"},
}
CUSTOMERS = {
    "north-customer-001": {"id": "north-customer-001", "tenant_id": "north-demo", "name": "North Synthetic"},
    "south-customer-001": {"id": "south-customer-001", "tenant_id": "south-demo", "name": "South Synthetic"},
}


def vulnerable_application(environ, start_response):
    """Synthetic API with an intentional BOLA flaw in customer object reads."""
    method = environ.get("REQUEST_METHOD", "GET").upper()
    path = environ.get("PATH_INFO", "/")
    token = environ.get("HTTP_AUTHORIZATION", "").removeprefix("Bearer ").strip()
    principal = PRINCIPALS.get(token)
    if principal is None:
        return _json(start_response, "401 Unauthorized", {"error": "authentication_required"})

    if method == "GET" and path.startswith("/api/customers/"):
        customer_id = path.rsplit("/", 1)[-1]
        customer = CUSTOMERS.get(customer_id)
        if customer is None:
            return _json(start_response, "404 Not Found", {"error": "not_found"})
        # INTENTIONAL FLAW: no customer["tenant_id"] == principal["tenant_id"] check.
        return _json(start_response, "200 OK", {"customer": customer["id"], "name": customer["name"]})

    return _json(start_response, "404 Not Found", {"error": "not_found"})


def _json(start_response, status, payload):
    body = json.dumps(payload, sort_keys=True).encode("utf-8")
    start_response(status, [("Content-Type", "application/json"), ("Content-Length", str(len(body)))])
    return [body]
