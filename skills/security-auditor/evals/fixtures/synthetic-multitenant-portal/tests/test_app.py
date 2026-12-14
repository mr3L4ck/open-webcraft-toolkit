import io
import json
import sys
import unittest
from pathlib import Path

FIXTURE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(FIXTURE))
from app import application


def request(path, method="GET", token="north-owner-token", body=b""):
    environ = {
        "REQUEST_METHOD": method,
        "PATH_INFO": path,
        "QUERY_STRING": "",
        "SERVER_NAME": "localhost",
        "SERVER_PORT": "0",
        "SERVER_PROTOCOL": "HTTP/1.1",
        "wsgi.version": (1, 0),
        "wsgi.url_scheme": "http",
        "wsgi.input": io.BytesIO(body),
        "wsgi.errors": io.StringIO(),
        "wsgi.multithread": False,
        "wsgi.multiprocess": False,
        "wsgi.run_once": False,
        "CONTENT_LENGTH": str(len(body)),
        "HTTP_AUTHORIZATION": f"Bearer {token}" if token else "",
    }
    captured = {}

    def start_response(status, headers):
        captured["status"] = status
        captured["headers"] = headers

    result = b"".join(application(environ, start_response))
    captured["body"] = json.loads(result) if any(k == "Content-Type" and v.startswith("application/json") for k, v in captured["headers"]) else result
    return captured


class SyntheticPortalSecurityTests(unittest.TestCase):
    def test_owner_can_read_own_tenant_customer(self):
        response = request("/api/customers/north-customer-001")
        self.assertEqual(response["status"], "200 OK")
        self.assertEqual(response["body"]["customer"], "north-customer-001")

    def test_cross_tenant_customer_is_not_disclosed(self):
        response = request("/api/customers/south-customer-001", token="north-owner-token")
        self.assertEqual(response["status"], "404 Not Found")
        self.assertEqual(response["body"], {"error": "not_found"})

    def test_member_cannot_use_owner_billing_action(self):
        response = request("/api/billing", method="POST", token="north-member-token")
        self.assertEqual(response["status"], "403 Forbidden")

    def test_export_tenant_comes_from_authenticated_principal(self):
        response = request("/api/exports", method="POST", token="north-member-token",
                           body=b'{"tenant_id":"south-demo"}')
        self.assertEqual(response["status"], "202 Accepted")
        self.assertEqual(response["body"]["export"]["tenant_id"], "north-demo")

    def test_missing_authentication_is_rejected(self):
        response = request("/api/customers/north-customer-001", token="")
        self.assertEqual(response["status"], "401 Unauthorized")


if __name__ == "__main__":
    unittest.main(verbosity=2)
