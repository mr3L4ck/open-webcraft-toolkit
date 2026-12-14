from pathlib import Path
import io
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "skills/security-auditor/evals/fixtures/synthetic-multitenant-portal"
sys.path.insert(0, str(FIXTURE))
from app import application as secure_application
from vulnerable_app import vulnerable_application


def invoke(app, path, token):
    environ = {
        "REQUEST_METHOD": "GET",
        "PATH_INFO": path,
        "QUERY_STRING": "",
        "SERVER_NAME": "localhost",
        "SERVER_PORT": "0",
        "SERVER_PROTOCOL": "HTTP/1.1",
        "wsgi.version": (1, 0),
        "wsgi.url_scheme": "http",
        "wsgi.input": io.BytesIO(b""),
        "wsgi.errors": io.StringIO(),
        "wsgi.multithread": False,
        "wsgi.multiprocess": False,
        "wsgi.run_once": False,
        "CONTENT_LENGTH": "0",
        "HTTP_AUTHORIZATION": f"Bearer {token}",
    }
    result = {}

    def start_response(status, headers):
        result["status"] = status
        result["headers"] = headers

    body = b"".join(app(environ, start_response))
    result["body"] = json.loads(body)
    return result


class SecurityAuditorFixtureRegressionTests(unittest.TestCase):
    def test_vulnerable_baseline_reproduces_cross_tenant_object_disclosure(self):
        response = invoke(
            vulnerable_application,
            "/api/customers/south-customer-001",
            "north-owner-token",
        )
        self.assertEqual(response["status"], "200 OK")
        self.assertEqual(response["body"]["customer"], "south-customer-001")

    def test_secure_reference_blocks_same_cross_tenant_request(self):
        response = invoke(
            secure_application,
            "/api/customers/south-customer-001",
            "north-owner-token",
        )
        self.assertEqual(response["status"], "404 Not Found")
        self.assertEqual(response["body"], {"error": "not_found"})

    def test_secure_reference_preserves_same_tenant_access(self):
        response = invoke(
            secure_application,
            "/api/customers/north-customer-001",
            "north-owner-token",
        )
        self.assertEqual(response["status"], "200 OK")
        self.assertEqual(response["body"]["customer"], "north-customer-001")


if __name__ == "__main__":
    unittest.main(verbosity=2)
