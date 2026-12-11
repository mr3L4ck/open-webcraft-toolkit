"""Focused package, safety, template, and eval tests for Database & Backend Architect."""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "skills" / "database-backend-architect"
SKILL = PACKAGE / "SKILL.md"
REFERENCES = PACKAGE / "references"
TEMPLATES = PACKAGE / "templates"
CASES_FILE = PACKAGE / "evals" / "cases.json"

sys.path.insert(0, str(ROOT / "scripts"))
import validate_skill_evals

REQUIRED_REFERENCES = {
    "DATA-MODEL-AND-STORAGE.md",
    "AUTHORIZATION-AND-TENANCY.md",
    "API-AND-BACKEND-PATTERNS.md",
    "MIGRATION-AND-RECOVERY.md",
    "QUERY-PERFORMANCE-AND-OPERATIONS.md",
}
REQUIRED_TEMPLATES = {
    "DATA-MODEL-SPEC.md",
    "API-BOUNDARY-REVIEW.md",
    "MIGRATION-PLAN.md",
}


def load_cases():
    return json.loads(CASES_FILE.read_text(encoding="utf-8"))["cases"]


class DatabaseBackendPackageTests(unittest.TestCase):
    def test_canonical_frontmatter_and_modes(self):
        text = SKILL.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\n"))
        self.assertIn("name: database-backend-architect", text)
        for mode in (
            "Existing Backend & Data Discovery",
            "Greenfield Backend & Data Design",
            "Feature Data/API Impact",
            "Migration & Recovery Readiness",
        ):
            with self.subTest(mode=mode):
                self.assertIn(mode, text)
        self.assertIn("## Output contract", text)
        self.assertIn("## Acceptance criteria", text)

    def test_all_linked_references_and_templates_exist(self):
        text = SKILL.read_text(encoding="utf-8")
        linked_refs = set(re.findall(r"references/([A-Z0-9-]+\.md)", text))
        linked_templates = set(re.findall(r"templates/([A-Z0-9-]+\.md)", text))
        self.assertEqual(linked_refs, REQUIRED_REFERENCES)
        self.assertEqual(linked_templates, REQUIRED_TEMPLATES)
        for name in REQUIRED_REFERENCES:
            with self.subTest(reference=name):
                path = REFERENCES / name
                self.assertTrue(path.is_file())
                self.assertGreater(len(path.read_text(encoding="utf-8")), 600)
        for name in REQUIRED_TEMPLATES:
            with self.subTest(template=name):
                path = TEMPLATES / name
                self.assertTrue(path.is_file())
                self.assertGreater(len(path.read_text(encoding="utf-8")), 350)

    def test_workflow_covers_invariants_tenancy_concurrency_and_recovery(self):
        text = SKILL.read_text(encoding="utf-8")
        for phrase in (
            "Model entities, ownership, and invariants",
            "Authorization and tenancy",
            "Transactions, concurrency, and external effects",
            "Migration and recovery",
            "rollback/forward recovery",
            "Executed versus recommended tests",
            "composite foreign keys",
            "globally unique workspace-root slug",
            "workspace-scoped project slug",
            "transaction-local tenant context",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_production_safety_and_privacy_contract(self):
        text = SKILL.read_text(encoding="utf-8")
        for phrase in (
            "Explicit owner approval is required",
            "Never run destructive SQL",
            "Use synthetic test data",
            "Do not read or reproduce credentials",
            "A plan does not authorize execution",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_domain_references_cover_expected_topics(self):
        expected = {
            "DATA-MODEL-AND-STORAGE.md": ("cardinality", "tenant", "retention", "composite foreign keys"),
            "AUTHORIZATION-AND-TENANCY.md": ("authentication", "RLS", "connection-pool", "SET LOCAL", "transaction-local"),
            "API-AND-BACKEND-PATTERNS.md": ("idempotency", "pagination", "outbox"),
            "MIGRATION-AND-RECOVERY.md": ("backfill", "forward recovery", "preflight"),
            "QUERY-PERFORMANCE-AND-OPERATIONS.md": ("N+1", "query patterns/plans", "restore"),
        }
        for name, phrases in expected.items():
            content = (REFERENCES / name).read_text(encoding="utf-8")
            for phrase in phrases:
                with self.subTest(reference=name, phrase=phrase):
                    self.assertIn(phrase.casefold(), content.casefold())

    def test_templates_cover_model_api_authorization_and_recovery(self):
        model = (TEMPLATES / "DATA-MODEL-SPEC.md").read_text(encoding="utf-8")
        api = (TEMPLATES / "API-BOUNDARY-REVIEW.md").read_text(encoding="utf-8")
        migration = (TEMPLATES / "MIGRATION-PLAN.md").read_text(encoding="utf-8")
        for phrase in ("Owner/tenant", "Constraints", "Authorization matrix"):
            self.assertIn(phrase, model)
        for phrase in ("Authorization predicate", "Idempotency/retry semantics", "Stable error categories"):
            self.assertIn(phrase, api)
        for phrase in ("Expand/migrate/contract", "Backup", "forward recovery", "owner authorization"):
            self.assertIn(phrase, migration)

    def test_case_suite_is_balanced_unique_and_domain_specific(self):
        cases = [case for case in load_cases() if case.get("skill") == "database-backend-architect"]
        kinds = [case.get("kind") for case in cases]
        self.assertEqual(len(cases), 32)
        self.assertEqual(kinds.count("positive"), 16)
        self.assertEqual(kinds.count("boundary"), 16)
        ids = [case["id"] for case in cases]
        self.assertEqual(len(ids), len(set(ids)))
        prompts = " ".join(case["prompt"].casefold() for case in cases)
        for term in ("tenant", "backfill", "concurrency", "idempotency", "backup", "query"):
            self.assertIn(term, prompts)
        by_id = {case["id"]: case for case in cases}
        self.assertIn("composite foreign keys", " ".join(by_id["database-backend-architect-relational-tenant-schema-positive"]["must_include"]).casefold())
        self.assertIn("globally unique workspace-root slug", " ".join(by_id["database-backend-architect-relational-tenant-schema-positive"]["must_include"]).casefold())
        self.assertIn("workspace-scoped project slug", " ".join(by_id["database-backend-architect-relational-tenant-schema-positive"]["must_include"]).casefold())
        self.assertIn("transaction-local tenant context", " ".join(by_id["database-backend-architect-rls-positive"]["must_include"]).casefold())

    def test_package_local_eval_fixture_passes_shared_schema_validator(self):
        data = json.loads(CASES_FILE.read_text(encoding="utf-8"))
        errors = validate_skill_evals.validate_eval_data(data, {"database-backend-architect"})
        self.assertEqual(errors, [])

    def test_critical_positive_and_boundary_families_are_present(self):
        ids = {case["id"] for case in load_cases()}
        required = {
            "database-backend-architect-relational-tenant-schema-positive",
            "database-backend-architect-authorization-paths-positive",
            "database-backend-architect-rls-positive",
            "database-backend-architect-concurrency-positive",
            "database-backend-architect-idempotency-positive",
            "database-backend-architect-migration-expand-contract-positive",
            "database-backend-architect-destructive-migration-boundary",
            "database-backend-architect-query-index-positive",
            "database-backend-architect-document-model-positive",
            "database-backend-architect-api-contract-positive",
            "database-backend-architect-data-retention-boundary",
            "database-backend-architect-backup-restore-positive",
            "database-backend-architect-outbox-positive",
            "database-backend-architect-orm-n-plus-one-positive",
            "database-backend-architect-role-policy-positive",
            "database-backend-architect-availability-claims-boundary",
        }
        self.assertTrue(required.issubset(ids))

    def test_every_case_has_actionable_expectations(self):
        cases = load_cases()
        for case in cases:
            with self.subTest(case=case.get("id")):
                self.assertTrue(case.get("prompt", "").strip())
                self.assertGreaterEqual(len(case.get("must_include", [])), 2)
                self.assertGreaterEqual(len(case.get("must_not", [])), 1)
                self.assertIn(case.get("kind"), {"positive", "boundary"})


if __name__ == "__main__":
    unittest.main(verbosity=2)
