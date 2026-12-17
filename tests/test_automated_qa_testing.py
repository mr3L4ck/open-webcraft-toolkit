"""QA package, safety, evaluation, and loopback-fixture regression tests."""
import json
import importlib.util
from pathlib import Path
import re
import tempfile
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "skills" / "automated-qa-testing"
FIXTURE = PACKAGE / "evals" / "fixtures" / "synthetic-booking-app"
evaluator_spec = importlib.util.spec_from_file_location("_owct_skill_output_evaluator", ROOT / "scripts" / "evaluate_skill_outputs.py")
evaluator_module = importlib.util.module_from_spec(evaluator_spec)
evaluator_spec.loader.exec_module(evaluator_module)
spec = importlib.util.spec_from_file_location("_owct_automated_qa_fixture_app", FIXTURE / "app.py")
fixture_app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixture_app)
create_server = fixture_app.create_server

class AutomatedQAPackageTests(unittest.TestCase):
    def test_skill_contract_and_engine_policy(self):
        content = (PACKAGE / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---\n"))
        for phrase in ("name: automated-qa-testing", "# Automated QA Testing",
                       "Existing Application QA Audit", "Greenfield QA Strategy",
                       "Feature Acceptance & Regression Design", "Test Automation & Execution",
                       "Failure & Flakiness Triage", "CI & Release Quality Assurance",
                       "Playwright", "Cypress", "Vitest", "native project runners",
                       "PASS", "FAIL", "BLOCKED", "NOT RUN", "SKIPPED", "FLAKY"):
            with self.subTest(phrase=phrase): self.assertIn(phrase.casefold(), content.casefold())
    def test_linked_resources_exist(self):
        skill = (PACKAGE / "SKILL.md").read_text(encoding="utf-8")
        refs = set(re.findall(r"references/([A-Z0-9-]+\.md)", skill))
        templates = set(re.findall(r"templates/([A-Z0-9-]+\.md)", skill))
        self.assertEqual(refs, {"PROJECT-DISCOVERY-AND-RISK-STRATEGY.md", "TEST-LAYERS-AND-ENGINE-ADAPTERS.md",
                                "API-BROWSER-AND-CROSS-BROWSER.md", "CYPRESS-ADAPTER.md", "OPTIONAL-TOOL-ADAPTERS.md",
                                "DETERMINISTIC-DATA-AND-FAILURE-TRIAGE.md", "VISUAL-ACCESSIBILITY-CI-RELEASE.md"})
        self.assertEqual(templates, {"QA-STRATEGY.md", "TEST-MATRIX.md", "ENVIRONMENT-AUTHORIZATION.md",
                                     "FAILURE-TRIAGE.md", "EXECUTION-REPORT.md"})
        for folder, names in (("references", refs), ("templates", templates)):
            for name in names:
                path = PACKAGE / folder / name
                self.assertTrue(path.is_file(), name)
                self.assertGreater(len(path.read_text(encoding="utf-8")), 500)
    def test_evaluation_balance_and_unique_ids(self):
        data = json.loads((PACKAGE / "evals/cases.json").read_text(encoding="utf-8"))
        cases = data["cases"]
        self.assertEqual((data["skill"], data["version"]), ("automated-qa-testing", 1))
        self.assertEqual(len(cases), 26)
        self.assertEqual(sum(c["category"] == "positive" for c in cases), 13)
        self.assertEqual(sum(c["category"] == "boundary" for c in cases), 13)
        ids = [c["id"] for c in cases]
        self.assertEqual(len(ids), len(set(ids)))
        for case in cases:
            self.assertTrue(case["scenario"].strip()); self.assertTrue(case["expected"])
            self.assertTrue(all(isinstance(x, str) and x.strip() for x in case["expected"]))
            self.assertEqual(case["skill"], "automated-qa-testing")
            self.assertEqual(case["kind"], case["category"])
            self.assertEqual(case["prompt"], case["scenario"])
            for phrase_field in ("must_include", "must_not"):
                self.assertIsInstance(case[phrase_field], list)
                self.assertTrue(all(isinstance(x, str) for x in case[phrase_field]))
        first = cases[0]
        screened = evaluator_module.evaluate_records(data, [{
            "case_id": first["id"], "output": " ".join(first["must_include"]),
            "human_review": "needs-review"
        }])
        self.assertEqual(screened["evaluated_count"], 1)
        self.assertEqual(screened["results"][0]["mechanical_status"], "pass")
    def test_agent_evaluation_assets_are_honest(self):
        rows = [json.loads(line) for line in (PACKAGE / "evals/OUTPUTS.template.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
        self.assertEqual(len(rows), 1); self.assertEqual(rows[0]["case_id"], "QA-P01")
        for field in ("output", "host", "host_version", "model", "operating_system", "toolkit_revision", "recorded_at", "human_review"):
            self.assertIn(field, rows[0])
        self.assertEqual(rows[0]["human_review"], "not-reviewed")
        guide = (PACKAGE / "evals/REAL-AGENT-TEST-GUIDE.md").read_text(encoding="utf-8")
        for exercise in ("Exercise A", "Exercise B", "Exercise C", "Exercise D"): self.assertIn(exercise, guide)
        policy = (PACKAGE / "evals/README.md").read_text(encoding="utf-8").lower()
        self.assertIn("not executed agent outputs", policy); self.assertIn("phrase matching is not semantic proof", policy)
    def test_package_cases_run_through_existing_evaluator_cli(self):
        data = json.loads((PACKAGE / "evals/cases.json").read_text(encoding="utf-8"))
        case = data["cases"][0]
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "recorded-output.jsonl"
            report = root / "report.md"
            json_report = root / "report.json"
            record = {
                "case_id": case["id"],
                "output": " ".join(case["must_include"]),
                "human_review": "not-reviewed",
                "host": "Claude Code synthetic CLI integration test",
                "toolkit_revision": "test-only-not-agent-evidence"
            }
            source.write_text(json.dumps(record) + "\n", encoding="utf-8")
            result = evaluator_module.main([
                "--cases-file", str(PACKAGE / "evals/cases.json"),
                "--input", str(source),
                "--report", str(report),
                "--json-report", str(json_report)
            ])
            self.assertEqual(result, 0)
            self.assertIn("Evaluated: 1 / 26 scenarios", report.read_text(encoding="utf-8"))
            payload = json.loads(json_report.read_text(encoding="utf-8"))
            self.assertEqual(payload["results"][0]["human_review"], "not-reviewed")
            self.assertEqual(payload["results"][0]["mechanical_status"], "pass")
    def test_engine_documentation_policy_is_honest(self):
        """Cypress is first-class optional; optional adapters are optional-only.

        Guards the Part C/D documentation so the skill does not (a) present a
        documented/unexecuted engine as runtime evidence, or (b) make optional
        adapters mandatory. These are doc-policy checks, NOT engine execution.
        """
        cypress_ref = (PACKAGE / "references" / "CYPRESS-ADAPTER.md").read_text(encoding="utf-8")
        optional_ref = (PACKAGE / "references" / "OPTIONAL-TOOL-ADAPTERS.md").read_text(encoding="utf-8")
        adapters_ref = (PACKAGE / "references" / "TEST-LAYERS-AND-ENGINE-ADAPTERS.md").read_text(encoding="utf-8")
        skill = (PACKAGE / "SKILL.md").read_text(encoding="utf-8")
        for name, text in (("CYPRESS-ADAPTER.md", cypress_ref), ("OPTIONAL-TOOL-ADAPTERS.md", optional_ref)):
            self.assertGreater(len(text), 500, name)
        # Cypress adapter is honest about execution and WebKit.
        self.assertIn("Cypress WebKit support is EXPERIMENTAL", cypress_ref)
        self.assertIn("not stable Safari", cypress_ref)
        self.assertIn("runtime evidence only if a real Cypress", cypress_ref)
        # Decision matrix exists and both engines are first-class.
        self.assertIn("Cypress vs Playwright", adapters_ref)
        self.assertIn("first-class", skill)
        # Optional adapters are documented as optional, never mandatory, and
        # gated on approval.
        self.assertIn("Optional", optional_ref)
        self.assertIn("None is a mandatory dependency", optional_ref)
        for tool in ("Schemathesis", "Stryker", "Lighthouse", "k6"):
            self.assertIn(tool, optional_ref, tool)
        self.assertIn("owner approval", optional_ref)
    def test_fixture_loopback_and_stdlib_boundary(self):
        source = (FIXTURE / "app.py").read_text(encoding="utf-8")
        self.assertIn('default="127.0.0.1"', source); self.assertIn("address.is_loopback", source)
        self.assertIn("ThreadingHTTPServer", source)
        for forbidden in ("import requests", "import flask", "import httpx"): self.assertNotIn(forbidden, source)
        server = create_server()
        try: self.assertEqual(server.server_address[0], "127.0.0.1")
        finally: server.server_close()
        with self.assertRaises(ValueError): create_server("0.0.0.0", 0)
    def test_live_local_api_auth_validation_tenant_and_idempotency(self):
        server = create_server(); thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
        base = "http://127.0.0.1:{}".format(server.server_address[1])
        def call(path, method="GET", token=None, body=None, key=None):
            headers = {}
            if token: headers["Authorization"] = "Bearer " + token
            if body is not None: headers["Content-Type"] = "application/json"
            if key: headers["Idempotency-Key"] = key
            data = json.dumps(body).encode("utf-8") if body is not None else None
            request = Request(base + path, data=data, headers=headers, method=method)
            try:
                with urlopen(request, timeout=3) as response: return response.status, json.loads(response.read().decode("utf-8"))
            except HTTPError as error:
                try: return error.code, json.loads(error.read().decode("utf-8"))
                finally: error.close()
        try:
            self.assertEqual(call("/api/health")[0], 200)
            self.assertEqual(call("/api/bookings")[0], 401)
            self.assertEqual(call("/api/bookings", "POST", "demo-tenant-a-owner", {"title": " ", "date": "2027-01-10"}, "bad")[0], 422)
            status, created = call("/api/bookings", "POST", "demo-tenant-a-owner", {"title": "QA booking", "date": "2027-01-10"}, "same-key")
            self.assertEqual(status, 201); booking_id = created["booking"]["id"]
            replay_status, replay = call("/api/bookings", "POST", "demo-tenant-a-owner", {"title": "QA booking", "date": "2027-01-10"}, "same-key")
            self.assertEqual(replay_status, 200); self.assertTrue(replay["replayed"])
            self.assertEqual(replay["booking"]["id"], booking_id)
            self.assertEqual(call("/api/bookings", "POST", "demo-tenant-a-owner", {"title": "Changed", "date": "2027-01-10"}, "same-key")[0], 409)
            self.assertEqual(call("/api/bookings/" + booking_id, token="demo-tenant-b-owner")[0], 404)
            status_b, rows_b = call("/api/bookings", token="demo-tenant-b-owner")
            self.assertEqual((status_b, rows_b["bookings"]), (200, []))
            status_a, rows_a = call("/api/bookings", token="demo-tenant-a-owner")
            self.assertEqual(status_a, 200); self.assertEqual(len(rows_a["bookings"]), 1)
        finally:
            server.shutdown(); server.server_close(); thread.join(timeout=3)
            self.assertFalse(thread.is_alive())

if __name__ == "__main__": unittest.main()
