import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "skills/security-auditor/evals/fixtures/high-impact-web-security"
sys.path.insert(0, str(FIXTURE))

import vulnerable_controls as vulnerable
import secure_controls as secure


class HighImpactSecurityFixtureTests(unittest.TestCase):
    def test_privileged_route_does_not_trust_request_role(self):
        self.assertTrue(vulnerable.admin_access_allowed("admin"))
        self.assertFalse(secure.admin_access_allowed({"user_id": "member-1", "role": "member"}))
        self.assertTrue(secure.admin_access_allowed({"user_id": "admin-1", "role": "admin"}))

    def test_sql_input_is_bound_as_parameter_not_interpolated(self):
        payload = "' OR '1'='1' --"
        vulnerable_query = vulnerable.build_customer_search_sql(payload)
        secure_query, parameters = secure.build_customer_search_query(payload)
        self.assertIn(payload, vulnerable_query)
        self.assertNotIn(payload, secure_query)
        self.assertEqual(parameters, (payload,))

    def test_command_input_remains_one_inert_argument(self):
        payload = "avatar.png; echo OWCT_SYNTHETIC_ONLY"
        vulnerable_command = vulnerable.build_image_conversion_command(payload)
        argv, shell = secure.build_image_conversion_argv(payload)
        self.assertIn(payload, vulnerable_command)
        self.assertFalse(shell)
        self.assertEqual(argv[2], payload)
        # The fixture never launches argv or the vulnerable command.

    def test_ssrf_reference_rejects_local_metadata_and_unapproved_hosts(self):
        self.assertTrue(vulnerable.accept_webhook_url("http://127.0.0.1:8080/"))
        self.assertTrue(vulnerable.accept_webhook_url("http://169.254.169.254/latest/meta-data/"))
        self.assertFalse(secure.allow_webhook_url("http://127.0.0.1:8080/"))
        self.assertFalse(secure.allow_webhook_url("http://169.254.169.254/latest/meta-data/"))
        self.assertFalse(secure.allow_webhook_url("https://hooks.partner.example.evil.example/"))
        self.assertFalse(secure.allow_webhook_url("https://hooks.partner.example@127.0.0.1/"))
        self.assertFalse(secure.allow_webhook_url("https://[::1]/"))
        self.assertTrue(secure.allow_webhook_url("https://hooks.partner.example/events"))

    def test_path_traversal_is_rejected_outside_temporary_root(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "uploads"
            root.mkdir()
            vulnerable_path = vulnerable.resolve_upload_path(root, "../outside.txt")
            self.assertNotEqual(vulnerable_path.parent, root.resolve())
            with self.assertRaisesRegex(ValueError, "path_outside_upload_root"):
                secure.resolve_upload_path_within_root(root, "../outside.txt")
            allowed = secure.resolve_upload_path_within_root(root, "avatar.png")
            self.assertEqual(allowed, (root / "avatar.png").resolve())

    def test_stored_xss_output_is_encoded(self):
        payload = "<script>syntheticOnly()</script>"
        self.assertIn(payload, vulnerable.render_comment(payload))
        rendered = secure.render_comment_safely(payload)
        self.assertNotIn(payload, rendered)
        self.assertIn("&lt;script&gt;", rendered)

    def test_duplicate_payment_submission_is_rejected_by_reference(self):
        key = "synthetic-payment-001"
        self.assertTrue(vulnerable.should_process_payment({key}, key))
        self.assertFalse(secure.should_process_payment({key}, key))
        self.assertTrue(secure.should_process_payment({key}, "synthetic-payment-002"))
        with self.assertRaisesRegex(ValueError, "idempotency_key_required"):
            secure.should_process_payment(set(), "")

    def test_fixture_is_inert_and_does_not_enable_external_execution(self):
        source = (FIXTURE / "vulnerable_controls.py").read_text(encoding="utf-8")
        secure_source = (FIXTURE / "secure_controls.py").read_text(encoding="utf-8")
        for prohibited in ("import requests", "import socket", "import subprocess", "os.system(", "urllib.request"):
            with self.subTest(prohibited=prohibited):
                self.assertNotIn(prohibited, source)
                self.assertNotIn(prohibited, secure_source)


if __name__ == "__main__":
    unittest.main(verbosity=2)
