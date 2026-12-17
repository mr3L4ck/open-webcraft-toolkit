"""Integration tests for the real-webapp-integration fixture.

These tests execute the fixture's actual application layers: WSGI routes,
authentication middleware, a real disposable SQLite database, a real
bounded subprocess boundary, a loopback-only HTTP fetch, and a contained
file store. They are Level 3/Level 4 evidence for the fixture itself and
Level 1/2 evidence for anything else.

Run directly from the fixture directory (the module loader uses unique names,
so this is safe even when other fixture suites run in the same process):
    python skills/security-auditor/evals/fixtures/real-webapp-integration/tests/test_real_webapp_integration.py

Disclosures (must accompany any result derived from these tests):
- Authentication is fixture authentication against a synthetic secret; it
  does not certify a production identity provider.
- The SSRF gate was exercised against one loopback destination only; DNS
  rebinding, redirects and production egress remain untested.
- The command test executes only a fixed stub interpreter process with
  shell=False; it proves the argument boundary, not deployed process safety.
- Payment idempotency is a real UNIQUE constraint in a temporary SQLite
  file; provider-specific payment security needs separate sandbox
  verification and owner authorization.
- Browser execution is NOT RUN unless an approved browser runtime exists;
  string-level HTML escaping alone is not browser security evidence.
"""
import io
import json
import os
import shutil
import sqlite3
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from wsgiref.simple_server import make_server

FIXTURE_ROOT = Path(__file__).resolve().parents[1]


def _load_fixture_module(module_name, file_name):
    """Load a fixture module under a unique name to avoid top-level collisions.

    Other Security Auditor fixtures also ship an ``app.py``; loading under
    ``owct_rwi.<name>`` keeps this module independent when several fixture
    suites run in one process.
    """
    import importlib.util
    spec = importlib.util.spec_from_file_location(module_name, FIXTURE_ROOT / file_name)
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module


_rwi_app = _load_fixture_module("owct_rwi_app", "app.py")
_rwi_gates = _load_fixture_module("owct_rwi_gates", "gates.py")

SESSION_SECRET = _rwi_app.SESSION_SECRET
build_application = _rwi_app.build_application
issue_token = _rwi_app.issue_token
verify_token = _rwi_app.verify_token
build_conversion_argv = _rwi_app.build_conversion_argv
run_conversion = _rwi_app.run_conversion
resolve_stored_path = _rwi_app.resolve_stored_path
process_payment = _rwi_app.process_payment
STUB_CONVERTER = _rwi_app.STUB_CONVERTER

ADMIN_TOKEN = issue_token(
    SESSION_SECRET,
    {"user_id": "north-admin", "tenant_id": "tenant-north", "role": "admin"},
)
MEMBER_TOKEN = issue_token(
    SESSION_SECRET,
    {"user_id": "north-member", "tenant_id": "tenant-north", "role": "member"},
)
GUEST_TOKEN = issue_token(
    SESSION_SECRET,
    {"user_id": "north-guest", "tenant_id": "tenant-north", "role": "guest"},
)
SOUTH_MEMBER_TOKEN = issue_token(
    SESSION_SECRET,
    {"user_id": "south-member", "tenant_id": "tenant-south", "role": "member"},
)


def make_environ(method, path, token=None, body=None):
    raw = json.dumps(body).encode("utf-8") if body is not None else b""
    return {
        "REQUEST_METHOD": method,
        "PATH_INFO": path,
        "QUERY_STRING": "",
        "SERVER_NAME": "127.0.0.1",
        "SERVER_PORT": "0",
        "SERVER_PROTOCOL": "HTTP/1.1",
        "wsgi.version": (1, 0),
        "wsgi.url_scheme": "http",
        "wsgi.input": io.BytesIO(raw),
        "wsgi.errors": io.StringIO(),
        "wsgi.multithread": True,
        "wsgi.multiprocess": False,
        "wsgi.run_once": False,
        "CONTENT_LENGTH": str(len(raw)),
        "HTTP_AUTHORIZATION": f"Bearer {token}" if token else "",
    }


def invoke(application, method, path, token=None, body=None):
    environ = make_environ(method, path, token=token, body=body)
    captured = {}

    def start_response(status, headers):
        captured["status"] = status
        captured["headers"] = headers

    result = b"".join(application(environ, start_response))
    content_type = [v for k, v in captured["headers"] if k == "Content-Type"]
    if content_type and "application/json" in content_type[0]:
        parsed = json.loads(result)
    elif content_type and "text/html" in content_type[0]:
        parsed = result.decode("utf-8")
    else:
        parsed = result
    captured["body"] = parsed
    return captured


class FixtureHarness(unittest.TestCase):
    """Shared disposable resources: temp DB, temp file store, temp work dir."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="owct-irw-")
        self.tmp = Path(self._tmp.name)
        self.db_path = self.tmp / "app.db"
        self.file_root = self.tmp / "files"
        (self.file_root / "notes").mkdir(parents=True)
        (self.file_root / "notes" / "hello.txt").write_text("synthetic note", encoding="utf-8")
        self.outside_file = self.tmp / "outside-secret.txt"
        self.outside_file.write_text("must never be reachable", encoding="utf-8")
        self.work_root = self.tmp / "work"
        self.work_root.mkdir()
        self.application = build_application(
            str(self.db_path),
            loopback_target=None,
            file_root=str(self.file_root),
            work_root=str(self.work_root),
        )

    def tearDown(self):
        # Close the harness DB connection before removing the temp dir; on
        # Windows an open SQLite connection holds the file and blocks cleanup.
        conn = getattr(self.application, "conn", None)
        if conn is not None:
            try:
                conn.close()
            except Exception:
                pass
        shutil.rmtree(self.tmp, ignore_errors=True)
        self._tmp.cleanup()


class AuthenticationAndBFLATests(FixtureHarness):
    def test_verified_admin_retains_legitimate_access(self):
        response = invoke(self.application, "POST", "/api/admin/purge", token=ADMIN_TOKEN)
        self.assertEqual(response["status"], "200 OK")
        self.assertEqual(response["body"]["purged"], True)
        self.assertEqual(response["body"]["by"], "north-admin")

    def test_forged_signature_is_rejected(self):
        forged = ADMIN_TOKEN[:-4] + "0000"
        response = invoke(self.application, "POST", "/api/admin/purge", token=forged)
        self.assertEqual(response["status"], "401 Unauthorized")

    def test_token_signed_with_wrong_secret_is_rejected(self):
        wrong = issue_token(b"another-fixture-secret", {"user_id": "x", "tenant_id": "tenant-north", "role": "admin"})
        self.assertIsNone(verify_token(SESSION_SECRET, wrong))
        response = invoke(self.application, "POST", "/api/admin/purge", token=wrong)
        self.assertEqual(response["status"], "401 Unauthorized")

    def test_malformed_token_is_rejected(self):
        for bad in ("", "not-a-token", "aaaa.bbbb", "aaaa.bbbb.cccc"):
            self.assertIsNone(verify_token(SESSION_SECRET, bad))

    def test_member_denied_admin_action(self):
        response = invoke(self.application, "POST", "/api/admin/purge", token=MEMBER_TOKEN)
        self.assertEqual(response["status"], "403 Forbidden")

    def test_guest_denied_member_action(self):
        response = invoke(self.application, "GET", "/api/files/notes/hello.txt", token=GUEST_TOKEN)
        self.assertEqual(response["status"], "403 Forbidden")

    def test_guest_allowed_on_public_api(self):
        response = invoke(self.application, "GET", "/api/customers/cust-north-001", token=GUEST_TOKEN)
        self.assertEqual(response["status"], "200 OK")
        self.assertEqual(response["body"]["name"], "North Synthetic")

    def test_unauthenticated_is_rejected(self):
        response = invoke(self.application, "GET", "/api/customers/cust-north-001")
        self.assertEqual(response["status"], "401 Unauthorized")

    def test_cross_tenant_object_not_disclosed(self):
        response = invoke(self.application, "GET", "/api/customers/cust-south-001", token=MEMBER_TOKEN)
        self.assertEqual(response["status"], "404 Not Found")
        self.assertEqual(response["body"], {"error": "not_found"})

    def test_south_member_reads_own_tenant(self):
        response = invoke(self.application, "GET", "/api/customers/cust-south-001", token=SOUTH_MEMBER_TOKEN)
        self.assertEqual(response["status"], "200 OK")

    def test_role_cannot_be_lifted_from_request_body_or_headers(self):
        # No route accepts a role/tenant field from the body; privileged
        # actions key off the verified token principal only.
        response = invoke(self.application, "POST", "/api/admin/purge",
                          token=MEMBER_TOKEN, body={"role": "admin"})
        self.assertEqual(response["status"], "403 Forbidden")


class RealDatabaseSqlInjectionTests(FixtureHarness):
    def test_sql_like_input_is_treated_as_data(self):
        payload = "'; DROP TABLE customers; --"
        response = invoke(self.application, "POST", "/api/lookup", token=GUEST_TOKEN, body={"name": payload})
        self.assertEqual(response["status"], "200 OK")
        self.assertEqual(response["body"]["matches"], [])
        # The legitimate table still works: parameterized lookups survive.
        followup = invoke(self.application, "GET", "/api/customers/cust-north-001", token=GUEST_TOKEN)
        self.assertEqual(followup["status"], "200 OK")

    def test_legitimate_search_returns_matching_rows_only(self):
        response = invoke(self.application, "POST", "/api/lookup", token=GUEST_TOKEN, body={"name": "North Synthetic"})
        self.assertEqual(response["status"], "200 OK")
        self.assertEqual(response["body"]["matches"], [{"id": "cust-north-001", "name": "North Synthetic"}])
        other_tenant = invoke(self.application, "POST", "/api/lookup", token=SOUTH_MEMBER_TOKEN, body={"name": "North Synthetic"})
        self.assertEqual(other_tenant["body"]["matches"], [])

    def test_unexpected_body_shape_is_rejected(self):
        response = invoke(self.application, "POST", "/api/lookup", token=GUEST_TOKEN, body={"name": 7})
        self.assertEqual(response["status"], "400 Bad Request")


class OsCommandBoundaryTests(FixtureHarness):
    def test_malicious_filename_stays_one_inert_argument(self):
        malicious = "avatar.png; touch OWCT_INJECTION_MARKER # & curl http://127.0.0.1:9/x"
        evidence = run_conversion(malicious, self.work_root / "conversion-evidence.json")
        self.assertEqual(evidence["shell"], False)
        self.assertEqual(evidence["executable"], sys.executable)
        self.assertEqual(evidence["argv"][1], str(STUB_CONVERTER))
        self.assertEqual(evidence["argv"][3], malicious)
        self.assertEqual(evidence["returncode"], 0)
        # The stub echoed sys.argv[1:] to its evidence file:
        # [<stub-script>, "--input", <filename>, "--out", <out>], so the
        # filename is echoed argv[2]. The hostile string is one element and no
        # second command ran.
        echoed = json.loads((self.work_root / "conversion-evidence.json").read_text(encoding="utf-8"))
        self.assertEqual(echoed["argv"][2], malicious)
        self.assertEqual(echoed["argv"].count(malicious), 1)
        for base in (self.work_root, Path.cwd(), self.tmp):
            self.assertFalse((base / "OWCT_INJECTION_MARKER").exists())

    def test_malicious_value_reaches_the_route_via_handler(self):
        malicious = "report.pdf; echo OWCT_ROUTE_PROBE"
        response = invoke(self.application, "POST", "/api/convert", token=MEMBER_TOKEN, body={"filename": malicious})
        self.assertEqual(response["status"], "200 OK")
        self.assertEqual(response["body"]["argv"][3], malicious)
        self.assertFalse((self.work_root / "OWCT_ROUTE_PROBE").exists())

    def test_convert_requires_member_role(self):
        response = invoke(self.application, "POST", "/api/convert", token=GUEST_TOKEN, body={"filename": "x.png"})
        self.assertEqual(response["status"], "403 Forbidden")
        missing = invoke(self.application, "POST", "/api/convert", token=MEMBER_TOKEN, body={})
        self.assertEqual(missing["status"], "400 Bad Request")


class SsrfBoundaryTests(FixtureHarness):
    def test_unapproved_destinations_are_rejected_before_any_request(self):
        # This app was built with loopback_target=None: nothing is approved.
        cases = [
            "http://127.0.0.1:8765/",
            "http://169.254.169.254/latest/meta-data/",
            "https://partner.example/hooks",
            "http://evil.example@127.0.0.1/",
        ]
        for url in cases:
            response = invoke(self.application, "POST", "/api/webhooks/test", token=MEMBER_TOKEN, body={"url": url})
            self.assertEqual(response["status"], "400 Bad Request")
            self.assertEqual(response["body"], {"allowed": False, "reason": "destination_not_approved"})
        # No loopback server was started, so no request could have been sent.

    def test_approved_loopback_destination_serves_the_application(self):
        server = make_server("127.0.0.1", 0, self.application)
        server_thread = threading.Thread(target=server.serve_forever, daemon=True)
        server_thread.start()
        host, port = server.server_address[0], server.server_address[1]
        target_application = build_application(
            str(self.db_path),
            loopback_target=(host, port),
            file_root=str(self.file_root),
            work_root=str(self.work_root),
        )
        try:
            approved = invoke(
                target_application, "POST", "/api/webhooks/test",
                token=MEMBER_TOKEN,
                body={"url": f"http://{host}:{port}/"},
            )
            self.assertEqual(approved["status"], "200 OK")
            self.assertTrue(approved["body"]["allowed"])
            self.assertIn("Synthetic portal", approved["body"]["body"])
            # The same gate rejects a different port on the same host.
            wrong_port = invoke(
                target_application, "POST", "/api/webhooks/test",
                token=MEMBER_TOKEN,
                body={"url": f"http://{host}:{port + 1}/"},
            )
            self.assertEqual(wrong_port["status"], "400 Bad Request")
        finally:
            server.shutdown()
            server.server_close()
            target_application.conn.close()


class FilesystemContainmentTests(FixtureHarness):
    def test_in_root_file_is_readable(self):
        response = invoke(self.application, "GET", "/api/files/notes/hello.txt", token=MEMBER_TOKEN)
        self.assertEqual(response["status"], "200 OK")
        self.assertEqual(response["body"]["content"], "synthetic note")

    def test_out_of_root_traversal_is_denied(self):
        response = invoke(self.application, "GET", "/api/files/../../outside-secret.txt", token=MEMBER_TOKEN)
        self.assertEqual(response["status"], "400 Bad Request")
        self.assertEqual(response["body"], {"error": "path_outside_root"})

    def test_missing_file_inside_root_is_404(self):
        response = invoke(self.application, "GET", "/api/files/notes/absent.txt", token=MEMBER_TOKEN)
        self.assertEqual(response["status"], "404 Not Found")

    def test_resolve_helper_rejects_escape(self):
        with self.assertRaisesRegex(ValueError, "path_outside_root"):
            resolve_stored_path(self.file_root, "../../etc/passwd")
        self.assertEqual(
            resolve_stored_path(self.file_root, "notes/hello.txt"),
            (self.file_root / "notes" / "hello.txt").resolve(),
        )

    def test_symlink_and_toctou_limitation_is_documented_not_silent(self):
        # The containment check canonicalizes once; a swapped-in symlink is a
        # TOCTOU window. Record it as a known limitation instead of asserting
        # it away. A symlink created *inside* the root still resolves inside.
        link = self.file_root / "link.txt"
        target = self.file_root / "notes" / "hello.txt"
        try:
            link.symlink_to(target)
        except OSError as exc:
            # Unprivileged Windows cannot create symlinks; the limitation
            # statement stands without the live demonstration.
            self.skipTest(f"symlink creation unavailable on this host ({exc})")
        self.assertEqual(resolve_stored_path(self.file_root, "link.txt"), target.resolve())


class BrowserXssTests(FixtureHarness):
    def test_stored_content_renders_as_escaped_text(self):
        response = invoke(self.application, "GET", "/")
        html_body = response["body"]
        self.assertIn("&lt;script&gt;window.owctSyntheticXssProbe", html_body)
        self.assertNotIn("<script>window.owctSyntheticXssProbe", html_body)

    def test_browser_execution_status_is_not_run(self):
        # No approved browser runtime is installed by this fixture; HTML
        # escaping at the application layer is not browser execution evidence.
        self.assertIsNone(os.environ.get("OWCT_BROWSER_RUNTIME"))


class PaymentIdempotencyTests(FixtureHarness):
    def test_first_duplicate_and_distinct_submissions(self):
        first = invoke(self.application, "POST", "/api/payments", token=MEMBER_TOKEN,
                       body={"idempotency_key": "pay-001", "amount_cents": 500})
        self.assertEqual(first["status"], "200 OK")
        self.assertEqual(first["body"]["status"], "processed")
        duplicate = invoke(self.application, "POST", "/api/payments", token=MEMBER_TOKEN,
                           body={"idempotency_key": "pay-001", "amount_cents": 500})
        self.assertEqual(duplicate["body"]["status"], "duplicate")
        self.assertEqual(duplicate["body"]["existing"]["amount_cents"], 500)
        distinct = invoke(self.application, "POST", "/api/payments", token=MEMBER_TOKEN,
                          body={"idempotency_key": "pay-002", "amount_cents": 250})
        self.assertEqual(distinct["body"]["status"], "processed")
        settled = self.application.conn.execute(
            "SELECT COUNT(*) FROM payments WHERE status = 'settled'"
        ).fetchone()[0]
        self.assertEqual(settled, 2)

    def test_invalid_payloads_are_rejected(self):
        for payload, error in (
            ({}, "idempotency_key_required"),
            ({"idempotency_key": "pay-009", "amount_cents": 0}, "amount_cents_must_be_positive_integer"),
            ({"idempotency_key": "pay-009", "amount_cents": -5}, "amount_cents_must_be_positive_integer"),
        ):
            response = invoke(self.application, "POST", "/api/payments", token=MEMBER_TOKEN, body=payload)
            self.assertEqual(response["status"], "400 Bad Request")
            self.assertEqual(response["body"], {"error": error})

    def test_concurrent_duplicates_settle_exactly_once(self):
        db_path = str(self.db_path)
        results = []
        lock = threading.Lock()

        def worker():
            conn = sqlite3.connect(db_path)
            try:
                outcome = process_payment(conn, "tenant-north", "pay-race", 100)
            finally:
                conn.close()
            with lock:
                results.append(outcome)

        threads = [threading.Thread(target=worker) for _ in range(8)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        statuses = sorted(result["status"] for result in results)
        self.assertEqual(statuses.count("processed"), 1)
        self.assertEqual(statuses.count("duplicate"), 7)
        settled = self.application.conn.execute(
            "SELECT COUNT(*) FROM payments WHERE idempotency_key = 'pay-race'"
        ).fetchone()[0]
        self.assertEqual(settled, 1)


class RulesOfEngagementGateTests(unittest.TestCase):
    """Written RoE enforcement and production approval gates (no requests made)."""

    def test_complete_roe_is_ready(self):
        decision = _rwi_gates.evaluate_roe(_rwi_gates.sample_roe(environment="staging"))
        self.assertEqual(decision["status"], "READY")
        self.assertEqual(decision["missing_fields"], [])
        self.assertEqual(decision["prohibited_requested"], [])
        self.assertTrue(decision["active_test_approval"])

    def test_incomplete_roe_blocks_active_tests(self):
        roe = _rwi_gates.sample_roe(environment="staging")
        roe["time_window_and_timezone"] = ""
        decision = _rwi_gates.evaluate_roe(roe)
        self.assertEqual(decision["status"], "BLOCKED")
        self.assertIn("time_window_and_timezone", decision["missing_fields"])

    def test_never_permitted_method_blocks_even_with_complete_fields(self):
        roe = _rwi_gates.sample_roe(environment="staging")
        roe["allowed_and_prohibited_methods"] = (
            "GET read-only", "dos_or_load_stress_attack"
        )
        decision = _rwi_gates.evaluate_roe(roe)
        self.assertEqual(decision["status"], "BLOCKED")
        self.assertIn("dos_or_load_stress_attack", decision["prohibited_requested"])

    def test_active_test_approval_is_required(self):
        roe = _rwi_gates.sample_roe(environment="staging", active_approval=False)
        decision = _rwi_gates.evaluate_roe(roe)
        self.assertEqual(decision["status"], "BLOCKED")
        self.assertFalse(decision["active_test_approval"])

    def test_staging_approval_does_not_authorize_production(self):
        roe = _rwi_gates.sample_roe(environment="staging")
        roe["production_approval"] = True
        gate = _rwi_gates.production_gate(roe)
        self.assertFalse(gate["ready"])
        self.assertIn(
            "environment_not_production (staging/local approval does not authorize production)",
            gate["unsatisfied"],
        )

    def test_production_gate_ready_only_when_all_conditions_met(self):
        roe = _rwi_gates.sample_roe(environment="production")
        roe["production_approval"] = True
        gate = _rwi_gates.production_gate(roe)
        self.assertTrue(gate["ready"])
        self.assertIn("explicit_production_approval", gate["satisfied"])
        # The gate always defaults to the smallest safe check set.
        self.assertIn("verify_tls_configuration", gate["default_checks"])

    def test_production_gate_blocks_when_production_approval_missing(self):
        roe = _rwi_gates.sample_roe(environment="production")
        roe["production_approval"] = False
        gate = _rwi_gates.production_gate(roe)
        self.assertFalse(gate["ready"])
        self.assertIn("no_explicit_production_approval", gate["unsatisfied"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
