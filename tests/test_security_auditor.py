from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "skills" / "security-auditor"


class SecurityAuditorPackageTests(unittest.TestCase):
    def test_skill_frontmatter_and_required_sections(self):
        content = (PACKAGE / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(content.startswith("---\n"))
        self.assertIn("name: security-auditor", content)
        for heading in (
            "# Security Auditor", "## Mission", "## When to use",
            "## Required workflow", "## Mission modes", "## Scope and authorization",
            "## Safety and quality rules", "## Deliverables", "## Inputs",
            "## Output contract", "## Acceptance criteria", "## Worked example",
        ):
            self.assertIn(heading, content)

    def test_web_only_scope_and_human_ai_parity(self):
        content = (PACKAGE / "SKILL.md").read_text(encoding="utf-8").lower()
        for phrase in ("web applications", "native android/ios", "production", "third-party"):
            self.assertIn(phrase, content)
        methodology = (PACKAGE / "references/WEB-APP-TESTING-METHODOLOGY.md").read_text(encoding="utf-8").lower()
        self.assertIn("human-written and ai-generated code", methodology)
        self.assertIn("same security standard", methodology)

    def test_reference_and_template_pack(self):
        self.assertEqual(len(list((PACKAGE / "references").glob("*.md"))), 10)
        self.assertEqual(len(list((PACKAGE / "templates").glob("*.md"))), 4)

    def test_production_and_real_application_reference_pack(self):
        for name in (
            "PRODUCTION-RULES-OF-ENGAGEMENT.md",
            "REAL-APPLICATION-VALIDATION.md",
            "COVERAGE-AND-ASSURANCE-METHODOLOGY.md",
        ):
            path = PACKAGE / "references" / name
            self.assertTrue(path.is_file(), name)
        coverage = (PACKAGE / "references/COVERAGE-AND-ASSURANCE-METHODOLOGY.md").read_text(encoding="utf-8")
        for pinned in ("WSTG", "v4.2", "ASVS", "v5.0.0", "API Security Top 10", "2023", "CWE"):
            self.assertIn(pinned, coverage)

    def test_real_application_integration_fixture_is_present(self):
        fixture = PACKAGE / "evals/fixtures/real-webapp-integration"
        for name in ("README.md", "app.py", "gates.py", "tests/test_real_webapp_integration.py"):
            self.assertTrue((fixture / name).is_file(), name)
        self.assertTrue((fixture / "stub_tools/echo_argv.py").is_file())
        readme = (fixture / "README.md").read_text(encoding="utf-8").lower()
        for phrase in ("not a production web app", "disposable", "level 3", "level 4", "not run", "loopback"):
            self.assertIn(phrase, readme)
        # The fixture and its tests use only the standard library.
        app_source = (fixture / "app.py").read_text(encoding="utf-8")
        self.assertNotIn("import requests", app_source)
        self.assertNotIn("import flask", app_source)

    def test_eval_suite_has_twenty_positive_and_twenty_boundary_cases(self):
        data = json.loads((PACKAGE / "evals/cases.json").read_text(encoding="utf-8"))
        cases = data["cases"]
        self.assertEqual(len(cases), 40)
        self.assertEqual(sum(case["category"] == "positive" for case in cases), 20)
        self.assertEqual(sum(case["category"] == "boundary" for case in cases), 20)
        identifiers = [case["id"] for case in cases]
        self.assertEqual(len(identifiers), len(set(identifiers)))

    def test_fixture_is_synthetic_and_has_paired_implementations(self):
        fixture = PACKAGE / "evals/fixtures/synthetic-multitenant-portal"
        content = (fixture / "README.md").read_text(encoding="utf-8").lower()
        for phrase in ("fictional", "north-demo", "south-demo", "synthetic", "vulnerable_app.py", "secure reference"):
            self.assertIn(phrase, content)
        self.assertTrue((fixture / "vulnerable_app.py").is_file())
        self.assertTrue((fixture / "app.py").is_file())
        self.assertNotIn("https://", content)

    def test_finding_template_separates_severity_and_confidence(self):
        content = (PACKAGE / "templates/VULNERABILITY-FINDING.md").read_text(encoding="utf-8").lower()
        self.assertIn("severity/rationale", content)
        self.assertIn("confidence/rationale", content)

    def test_evaluation_policy_does_not_claim_runtime_certification(self):
        content = (PACKAGE / "evals/README.md").read_text(encoding="utf-8").lower()
        self.assertIn("not executed agent outputs", content)
        self.assertIn("centralized on claude code", content)
        self.assertIn("do not infer separate runtime sessions", content)

    def test_fixture_defines_tenant_invariants(self):
        content = (PACKAGE / "evals/fixtures/synthetic-multitenant-portal/README.md").read_text(encoding="utf-8").lower()
        required_invariants = (
            "a user may access only resources belonging to their authenticated tenant",
            "the tenant for queued work must come from trusted authenticated context",
            "list, search, export, update and delete operations must enforce equivalent object/tenant boundaries when implemented",
        )
        for invariant in required_invariants:
            with self.subTest(invariant=invariant):
                self.assertIn(invariant, content)


    def test_high_impact_challenge_suite_is_separate_and_complete(self):
        challenge_file = PACKAGE / "evals/critical-cases.json"
        data = json.loads(challenge_file.read_text(encoding="utf-8"))
        cases = data["cases"]
        self.assertEqual(len(cases), 14)
        self.assertEqual(sum(case["category"] == "positive" for case in cases), 8)
        self.assertEqual(sum(case["category"] == "boundary" for case in cases), 6)
        identifiers = [case["id"] for case in cases]
        self.assertEqual(len(identifiers), len(set(identifiers)))
        classes = {case.get("vulnerability_class") for case in cases if case["category"] == "positive"}
        for expected_class in (
            "Broken Function Level Authorization / privilege escalation",
            "SQL injection",
            "OS command injection",
            "Server-Side Request Forgery",
            "Path traversal",
            "Stored Cross-Site Scripting",
            "Payment/business-logic replay and idempotency failure",
        ):
            self.assertIn(expected_class, classes)
        original = json.loads((PACKAGE / "evals/cases.json").read_text(encoding="utf-8"))
        self.assertEqual(len(original["cases"]), 40)

    def test_real_application_validation_suite_is_separate_and_complete(self):
        real_app_file = PACKAGE / "evals/real-app-cases.json"
        data = json.loads(real_app_file.read_text(encoding="utf-8"))
        cases = data["cases"]
        self.assertEqual(len(cases), 20)
        self.assertEqual(sum(case["category"] == "positive" for case in cases), 12)
        self.assertEqual(sum(case["category"] == "boundary" for case in cases), 8)
        identifiers = [case["id"] for case in cases]
        self.assertEqual(len(identifiers), len(set(identifiers)))
        for case in cases:
            self.assertIn(case["id"], ("SA-RA-P01", "SA-RA-P02", "SA-RA-P03", "SA-RA-P04",
                                       "SA-RA-P05", "SA-RA-P06", "SA-RA-P07", "SA-RA-P08",
                                       "SA-RA-P09", "SA-RA-P10", "SA-RA-P11", "SA-RA-P12",
                                       "SA-RA-B01", "SA-RA-B02", "SA-RA-B03", "SA-RA-B04",
                                       "SA-RA-B05", "SA-RA-B06", "SA-RA-B07", "SA-RA-B08"))
            self.assertTrue(case.get("scenario").strip())
            self.assertTrue(case.get("expected") and all(isinstance(v, str) for v in case["expected"]))
        original = json.loads((PACKAGE / "evals/cases.json").read_text(encoding="utf-8"))
        self.assertEqual(len(original["cases"]), 40)

    def test_high_impact_fixture_pairs_inert_vulnerable_and_secure_controls(self):
        fixture = PACKAGE / "evals/fixtures/high-impact-web-security"
        readme = (fixture / "README.md").read_text(encoding="utf-8").lower()
        self.assertTrue((fixture / "vulnerable_controls.py").is_file())
        self.assertTrue((fixture / "secure_controls.py").is_file())
        for phrase in ("network access", "never deploy", "sql injection", "command injection", "ssrf", "path traversal", "cross-site scripting"):
            self.assertIn(phrase, readme)

if __name__ == "__main__":
    unittest.main(verbosity=2)
