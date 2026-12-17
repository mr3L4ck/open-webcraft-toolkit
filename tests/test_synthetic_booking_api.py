"""API regression tests for the synthetic booking fixture.

Loopback-only, Python standard library only, no browser required. Every test
starts an ephemeral fixture server on an OS-assigned port and shuts it down
in tearDown; all data is synthetic and in-memory.

Complements tests/test_automated_qa_testing.py without duplicating its
assertions. Covers: unauthenticated POST and read-by-id, malformed and
non-object JSON bodies, oversized inputs, missing/oversized idempotency
keys, title boundaries, the date contract, cross-tenant idempotency scope,
unknown/malformed booking ids, the served HTML smoke check, write
postconditions, a concurrent same-key race, and a disposable-copy
defect-diagnosis-and-repair demonstration that never touches the real
fixture.
"""
import hashlib
import http.client
import importlib.util
import json
import tempfile
import threading
from pathlib import Path
import unittest
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "skills" / "automated-qa-testing" / "evals" / "fixtures" / "synthetic-booking-app"

spec = importlib.util.spec_from_file_location("_owct_synthetic_booking_api_app", FIXTURE / "app.py")
fixture_app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture_app)
create_server = fixture_app.create_server

TENANT_A = "demo-tenant-a-owner"
TENANT_B = "demo-tenant-b-owner"
INVENTORY_DATE = "2027-01-10"


def booking_call(base, path, method="GET", token=None, body=None, key=None, raw=None, auth_header=None):
    """Issue one request against the fixture; return (status, parsed JSON body).

    Uses a fresh http.client connection per call with a bounded transport-level
    retry. The fixture is an HTTP/1.0 ThreadingHTTPServer; on two rejection
    paths (401 unauthenticated, and 400 when the body exceeds 8192 bytes) it
    sends the response and closes the connection WITHOUT draining a pending
    request body. On Windows loopback the client's in-flight body write can
    collide with that close, surfacing a ConnectionResetError/BadStatusLine in
    getresponse() (first observed 1/10 in test_unauthenticated_post_is_denied
    and 1/8 full-discovery in test_oversized_inputs_rejected, 2026-12-16).
    This is a test-transport artifact, not a product behavior. The retry only
    targets connection-level I/O errors and is never used to paper over a
    completed HTTP response: once a real status is read it is returned
    verbatim for the caller to assert. No product assertion is weakened.
    """
    parsed = urlparse(base)
    headers = {}
    if auth_header is not None:
        headers["Authorization"] = auth_header
    elif token:
        headers["Authorization"] = "Bearer " + token
    if key:
        headers["Idempotency-Key"] = key
    payload = None
    if raw is not None:
        payload = raw
        headers["Content-Type"] = "application/json"
    elif body is not None:
        payload = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    last_error = None
    for _ in range(5):
        conn = http.client.HTTPConnection(parsed.hostname, parsed.port, timeout=3)
        try:
            conn.request(method, path, body=payload, headers=headers)
            response = conn.getresponse()
            data = response.read().decode("utf-8")
            return response.status, json.loads(data)
        except (http.client.HTTPException, ConnectionResetError, ConnectionAbortedError,
                TimeoutError, BrokenPipeError, OSError) as error:
            last_error = error
        finally:
            conn.close()
    raise RuntimeError(
        "transport-level I/O error after 5 attempts ({}): {!r}".format(type(last_error).__name__, last_error))


class EphemeralBookingServer:
    """Loopback-only fixture server on an OS-assigned port with fresh state."""

    def __init__(self):
        self.server = create_server()
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.base = "http://127.0.0.1:{}".format(self.server.server_address[1])

    def stop(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=3)

    def call(self, *args, **kwargs):
        return booking_call(self.base, *args, **kwargs)

    def create(self, token, key, title="Regression booking", date=INVENTORY_DATE):
        return self.call("/api/bookings", "POST", token, {"title": title, "date": date}, key)


class SyntheticBookingApiRegressionTests(unittest.TestCase):
    def setUp(self):
        self.server = EphemeralBookingServer()

    def tearDown(self):
        self.server.stop()
        self.assertFalse(self.server.thread.is_alive())

    def test_unauthenticated_post_is_denied(self):
        created, body = self.server.create(TENANT_A, "pre-key")
        self.assertEqual(created, 201)
        status, denied = self.server.call(
            "/api/bookings", "POST", None, {"title": "No auth", "date": INVENTORY_DATE}, "k")
        self.assertEqual((status, denied), (401, {"error": "authentication_required"}))
        # Store unchanged: still exactly the one pre-existing record.
        status, rows = self.server.call("/api/bookings", token=TENANT_A)
        self.assertEqual(status, 200)
        self.assertEqual([row["id"] for row in rows["bookings"]], [body["booking"]["id"]])

    def test_unauthenticated_and_malformed_auth_read_by_id_denied(self):
        created, body = self.server.create(TENANT_A, "auth-key")
        booking_id = body["booking"]["id"]
        status, denied = self.server.call("/api/bookings/" + booking_id)
        self.assertEqual((status, denied), (401, {"error": "authentication_required"}))
        # Token without the "Bearer " prefix is not a valid identity.
        status, denied = self.server.call(
            "/api/bookings/" + booking_id, auth_header=TENANT_A)
        self.assertEqual((status, denied), (401, {"error": "authentication_required"}))

    def test_malformed_and_non_object_json_rejected(self):
        for label, raw in (("array", b"[1, 2, 3]"),
                           ("string", b'"oops"'),
                           ("number", b"12345"),
                           ("broken-json", b"{not json"),
                           ("empty-body", b"")):
            with self.subTest(raw=label):
                status, body = self.server.call(
                    "/api/bookings", "POST", TENANT_A, key="bad-json", raw=raw)
                self.assertEqual((status, body), (400, {"error": "invalid_json"}))
        status, rows = self.server.call("/api/bookings", token=TENANT_A)
        self.assertEqual(rows["bookings"], [])

    def test_missing_or_non_string_fields_rejected(self):
        for label, body in (("non-string-title", {"title": 7, "date": INVENTORY_DATE}),
                            ("missing-title", {"date": INVENTORY_DATE}),
                            ("non-string-date", {"title": "X", "date": 7}),
                            ("missing-date", {"title": "X"})):
            with self.subTest(body=label):
                status, result = self.server.call("/api/bookings", "POST", TENANT_A, body, "field-key")
                self.assertEqual(status, 422)
                self.assertIn(result["error"], ("invalid_title", "invalid_date"))
        status, rows = self.server.call("/api/bookings", token=TENANT_A)
        self.assertEqual(rows["bookings"], [])

    def test_title_boundary_values(self):
        title_120 = "t" * 120
        status, body = self.server.call(
            "/api/bookings", "POST", TENANT_A, {"title": title_120, "date": INVENTORY_DATE}, "title-120")
        self.assertEqual(status, 201)
        self.assertEqual(body["booking"]["title"], title_120)
        status, body = self.server.call(
            "/api/bookings", "POST", TENANT_A, {"title": "u" * 121, "date": INVENTORY_DATE}, "title-121")
        self.assertEqual((status, body), (422, {"error": "invalid_title"}))
        status, body = self.server.call(
            "/api/bookings", "POST", TENANT_A, {"title": "  padded  ", "date": INVENTORY_DATE}, "title-pad")
        self.assertEqual(status, 201)
        self.assertEqual(body["booking"]["title"], "padded")

    def test_date_contract(self):
        status, body = self.server.call(
            "/api/bookings", "POST", TENANT_A, {"title": "Canonical", "date": "2027-01-10"}, "date-canonical")
        self.assertEqual(status, 201)
        self.assertEqual(body["booking"]["date"], "2027-01-10")
        # Impossible calendar day: rejected.
        status, body = self.server.call(
            "/api/bookings", "POST", TENANT_A, {"title": "Impossible", "date": "2027-02-30"}, "date-impossible")
        self.assertEqual((status, body), (422, {"error": "invalid_date"}))
        # Timestamp: the date field is date-only, not a datetime.
        status, body = self.server.call(
            "/api/bookings", "POST", TENANT_A, {"title": "Timestamp", "date": "2027-01-10T00:00:00"}, "date-ts")
        self.assertEqual((status, body), (422, {"error": "invalid_date"}))
        # Compact YYYYMMDD: the fixture contract does not require canonical
        # YYYY-MM-DD; Python >= 3.11 fromisoformat accepts it, and the value is
        # stored verbatim (no normalization). This assertion pins that
        # behavior; if a canonicalization change is made, this test fails and
        # forces an intentional decision.
        status, body = self.server.call(
            "/api/bookings", "POST", TENANT_A, {"title": "Compact", "date": "20270110"}, "date-compact")
        self.assertEqual(status, 201)
        self.assertEqual(body["booking"]["date"], "20270110")

    def test_missing_idempotency_key_rejected(self):
        status, body = self.server.call("/api/bookings", "POST", TENANT_A,
                                        {"title": "No key", "date": INVENTORY_DATE})
        self.assertEqual((status, body), (400, {"error": "idempotency_key_required"}))
        status, rows = self.server.call("/api/bookings", token=TENANT_A)
        self.assertEqual(rows["bookings"], [])

    def test_oversized_inputs_rejected(self):
        # 128-character key is the allowed boundary; 129 is rejected.
        status, _ = self.server.call("/api/bookings", "POST", TENANT_A,
                                     {"title": "Boundary", "date": INVENTORY_DATE}, "k" * 128)
        self.assertEqual(status, 201)
        status, body = self.server.call("/api/bookings", "POST", TENANT_A,
                                        {"title": "Oversized key", "date": INVENTORY_DATE}, "k" * 129)
        self.assertEqual((status, body), (400, {"error": "idempotency_key_required"}))
        # Body limit (8192 bytes) trips before field validation: a 9000-char
        # title makes the payload too large, so the answer is 400, not 422.
        status, body = self.server.call("/api/bookings", "POST", TENANT_A,
                                        {"title": "t" * 9000, "date": INVENTORY_DATE}, "big-body")
        self.assertEqual((status, body), (400, {"error": "invalid_json"}))
        # Invariant: the oversized input created no record.
        status, rows = self.server.call("/api/bookings", token=TENANT_A)
        # Only the 128-key booking and nothing else exists.
        self.assertEqual(len(rows["bookings"]), 1)
        self.assertEqual(rows["bookings"][0]["title"], "Boundary")

    def test_same_key_across_tenants_is_independent(self):
        status_a, body_a = self.server.create(TENANT_A, "shared-key")
        status_b, body_b = self.server.create(TENANT_B, "shared-key")
        self.assertEqual((status_a, status_b), (201, 201))
        self.assertNotEqual(body_a["booking"]["id"], body_b["booking"]["id"])
        # Each tenant's idempotency scope is its own: replay still works per tenant.
        replay_status, replay = self.server.call("/api/bookings", "POST", TENANT_A,
                                                 {"title": "Regression booking", "date": INVENTORY_DATE}, "shared-key")
        self.assertEqual((replay_status, replay["replayed"]), (200, True))
        self.assertEqual(replay["booking"]["id"], body_a["booking"]["id"])
        status_a, rows_a = self.server.call("/api/bookings", token=TENANT_A)
        status_b, rows_b = self.server.call("/api/bookings", token=TENANT_B)
        self.assertEqual([row["id"] for row in rows_a["bookings"]], [body_a["booking"]["id"]])
        self.assertEqual([row["id"] for row in rows_b["bookings"]], [body_b["booking"]["id"]])

    def test_unknown_and_malformed_booking_ids_return_404(self):
        for path in ("/api/bookings/nope", "/api/bookings/bk-123", "/api/bookings/bk-0000"):
            with self.subTest(path=path):
                status, body = self.server.call(path, token=TENANT_A)
                self.assertEqual((status, body), (404, {"error": "not_found"}))

    def test_health_and_served_page_smoke(self):
        status, body = self.server.call("/api/health")
        self.assertEqual((status, body), (200, {"status": "ok", "fixture": "synthetic"}))
        status, body = self.server.call("/api/unknown", token=TENANT_A)
        self.assertEqual((status, body), (404, {"error": "not_found"}))
        # API-level smoke: the page is served with the booking form. No browser
        # execution involved.
        parsed = urlparse(self.server.base)
        conn = http.client.HTTPConnection(parsed.hostname, parsed.port, timeout=3)
        try:
            conn.request("GET", "/")
            response = conn.getresponse()
            self.assertEqual(response.status, 200)
            self.assertIn("text/html", response.getheader("Content-Type", ""))
            page = response.read().decode("utf-8")
        finally:
            conn.close()
        self.assertIn('id="booking-form"', page)

    def test_created_booking_postconditions(self):
        status, body = self.server.create(TENANT_A, "post-key", title="  Audit title  ")
        self.assertEqual(status, 201)
        record = body["booking"]
        self.assertTrue(record["id"].startswith("bk-"))
        self.assertEqual(record["tenant"], "tenant-a")
        self.assertEqual(record["created_by_role"], "owner")
        self.assertEqual(record["status"], "confirmed")
        self.assertEqual(record["title"], "Audit title")
        # Read-by-id and list reflect the server-side postconditions.
        status, read = self.server.call("/api/bookings/" + record["id"], token=TENANT_A)
        self.assertEqual((status, read["booking"]["title"], read["booking"]["status"]),
                         (200, "Audit title", "confirmed"))
        status, rows = self.server.call("/api/bookings", token=TENANT_A)
        self.assertEqual(len(rows["bookings"]), 1)
        self.assertEqual(rows["bookings"][0], record)

    def test_concurrent_same_key_race_creates_single_record(self):
        outcomes = []

        def post():
            outcomes.append(self.server.call("/api/bookings", "POST", TENANT_A,
                                             {"title": "Race", "date": INVENTORY_DATE}, "race-key")[0])

        threads = [threading.Thread(target=post) for _ in range(4)]
        for thread in threads: thread.start()
        for thread in threads: thread.join(timeout=5)
        self.assertEqual(sorted(outcomes), [200, 200, 200, 201])
        status, rows = self.server.call("/api/bookings", token=TENANT_A)
        self.assertEqual(len(rows["bookings"]), 1)
        self.assertEqual(rows["bookings"][0]["title"], "Race")


class FixtureDefectTriageDemoTests(unittest.TestCase):
    """Failure-diagnosis and safe-repair demonstration on a disposable copy.

    The real fixture is never modified: a copy lives in a temp directory, the
    tenant-isolation invariant line is corrupted, the regression check is shown
    to pass on the pristine baseline, fail on the defective copy (first-failure
    evidence), pass again after the repair restores the original byte-for-byte,
    and the fixture file is verified untouched.
    """

    INVENTORY_LINE = 'if row["tenant"] == identity["tenant"]'

    def _pristine_bytes(self):
        return (FIXTURE / "app.py").read_bytes()

    def _load_module(self, name, source_bytes, path):
        path.write_bytes(source_bytes)
        module_spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(module_spec)
        module_spec.loader.exec_module(module)
        return module

    def _isolation_check(self, module):
        """Returns (isolation_holds, leak_row_or_None): tenant B must see no tenant A booking."""
        server = module.create_server()
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = "http://127.0.0.1:{}".format(server.server_address[1])
        try:
            created, body = booking_call(base, "/api/bookings", "POST", TENANT_A,
                                        {"title": "Tenant A only", "date": INVENTORY_DATE}, "triage-key")
            assert created == 201, "setup write failed: {}".format(body)
            status, rows = booking_call(base, "/api/bookings", token=TENANT_B)
            leaked = [row for row in rows["bookings"] if row["tenant"] == "tenant-a"]
            return (not leaked, leaked)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=3)

    def test_defect_injected_diagnosed_and_repaired_in_disposable_copy(self):
        pristine = self._pristine_bytes()
        pristine_hash = hashlib.sha256(pristine).hexdigest()
        inventory_line = self.INVENTORY_LINE.encode("utf-8")
        self.assertIn(inventory_line, pristine)
        defective = pristine.replace(inventory_line, b"if True")
        self.assertNotEqual(defective, pristine)
        with tempfile.TemporaryDirectory() as folder:
            tmp = Path(folder) / "app.py"
            # 1. Pristine baseline: the check passes (proves the check itself is sound).
            holds, _ = self._isolation_check(self._load_module("_qa_triage_pristine", pristine, tmp))
            self.assertTrue(holds, "pristine fixture failed its own invariant baseline")
            # 2. Inject defect into the disposable copy only: cross-tenant leak.
            holds, leaked = self._isolation_check(self._load_module("_qa_triage_defective", defective, tmp))
            self.assertFalse(holds, "defective copy unexpectedly passed isolation check")
            first_failure = {"check": "tenant B list contains tenant A booking",
                             "leaked": [row["id"] for row in leaked],
                             "classification": "product defect: invariant 2 (tenant isolation) violated"}
            # 3. Safe repair: restore the original bytes verbatim (no rewrites).
            holds, _ = self._isolation_check(self._load_module("_qa_triage_repaired", pristine, tmp))
            self.assertTrue(holds, "repaired copy still leaks tenants")
            self.assertEqual(tmp.read_bytes(), pristine)
        # 4. No residue: the real fixture file is untouched.
        self.assertEqual(hashlib.sha256((FIXTURE / "app.py").read_bytes()).hexdigest(), pristine_hash)
        # The captured first-failure evidence is available for the report.
        self.assertEqual(first_failure["classification"].split(":")[0], "product defect")


if __name__ == "__main__":
    unittest.main()
