"""Static regression tests for the Project Memory skill package and its bundled resources."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "project-memory" / "SKILL.md"
TEMPLATES = ROOT / "templates" / "project-memory"
BUNDLED_TEMPLATES = ROOT / "skills" / "project-memory" / "templates"
REFERENCES = ROOT / "skills" / "project-memory" / "references"
CASES_FILE = ROOT / "evals" / "cases.json"

REQUIRED_SECTIONS = (
    "## Mission",
    "## Core operating promise",
    "## When to use",
    "## Operating modes",
    "## Update authorization and autonomy",
    "## Evidence and source-of-truth model",
    "## Required workflow",
    "## Incremental maintenance triggers",
    "## Cross-agent handoff protocol",
    "## Memory file contract",
    "## Safety and quality rules",
    "## Failure handling",
    "## Deliverables",
    "## Inputs and assumptions",
    "## Output contract",
    "## Acceptance criteria",
    "## Worked Example",
)

TEMPLATE_REQUIREMENTS = {
    "PROJECT.md": ("Product overview", "Verified technology choices", "Unknowns and assumptions", "Feature inventory"),
    "ARCHITECTURE.md": ("Component inventory", "Authentication and authorization", "Failure paths"),
    "DECISIONS.md": ("Append-only", "Decision entry template", "Supersedes decision ID", "Approval evidence"),
    "STATUS.md": ("Verification metadata", "Completed and verified", "Next-agent hand-off", "One next safe action"),
    "SECURITY.md": ("Review metadata and authorization", "Sanitized findings", "Never paste a token", "Not checked"),
}

REFERENCE_REQUIREMENTS = {
    "MEMORY-UPDATE-POLICY.md": ("Action matrix", "Ask owner", "Append new entries", "public/shared repository"),
    "PROJECT-INSPECTION-CHECKLIST.md": ("Project boundary", "Security and trust boundaries", "Memory reconciliation", "Write and verify"),
    "CROSS-AGENT-HANDOFF.md": ("Handoff metadata", "Verified current state", "Approval boundaries", "One next safe action", "Receiving-agent protocol", "Receiving-agent acknowledgment", "Handoff validation"),
    "PROJECT-MODEL-PLAYBOOK.md": ("Trace critical journeys end to end", "authorization matrix", "data lineage", "Evidence and coverage model", "AI-generated / vibe-coded project checks"),
    "CONTEXT-REFRESH-AND-LIFECYCLE.md": ("task-start and task-end refreshes", "Refresh trigger matrix", "not a background daemon", "Project lifecycle model and evidence gates", "Idempotence and change control"),
}


class ProjectMemoryPackageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill = SKILL.read_text(encoding="utf-8")
        cls.lower = cls.skill.lower()

    def test_skill_contains_complete_lifecycle_contract(self):
        for heading in REQUIRED_SECTIONS:
            with self.subTest(heading=heading):
                self.assertIn(heading, self.skill)

    def test_all_operating_modes_are_explicit(self):
        for phrase in (
            "Existing-project initialization",
            "Greenfield initialization",
            "Resume / reconciliation",
            "Incremental maintenance",
            "Read-only audit",
            "Cross-agent handoff",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase.lower(), self.lower)

    def test_evidence_labels_and_conflict_precedence_are_explicit(self):
        for phrase in (
            "Verified", "Owner-stated", "Observed", "Accepted", "Proposed",
            "Assumption", "Unknown", "Stale / Superseded",
            "owner intent", "current source/configuration",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase.lower(), self.lower)

    def test_routine_autonomy_and_approval_boundaries_are_explicit(self):
        for phrase in (
            "routine updates that may be made automatically",
            "actions requiring explicit owner approval",
            "do not infer owner acceptance from silence",
            "routine autonomy is limited to .project-memory/",
            "do not stage, commit, push",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase.lower(), self.lower)

    def test_global_skill_availability_does_not_make_project_memory_global(self):
        self.assertIn("global installation makes the skill available across projects", self.lower)
        self.assertIn("never put project-specific memory in the user's home-level agent directory", self.lower)

    def test_incremental_maintenance_does_not_require_rewriting_all_five_files(self):
        self.assertIn("update only the relevant file or section", self.lower)
        self.assertIn("do not force a full five-file rewrite", self.lower)

    def test_commands_and_test_results_must_be_observed(self):
        self.assertIn("exact checks actually run", self.lower)
        self.assertIn("planned command", self.lower)
        self.assertIn("not run", self.lower)

    def test_sensitive_data_and_public_repository_risk_are_covered(self):
        for phrase in ("private keys", "customer exports", "payment credentials",
                       "public/shared repository", "secret values", "redacted"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase.lower(), self.lower)

    def test_decision_history_is_append_only_and_owner_accepted(self):
        self.assertIn("append-only decision history", self.lower)
        self.assertIn("owner approval is required before marking a decision Accepted".lower(), self.lower)
        self.assertIn("never rewrite old entries", self.lower)

    def test_five_templates_are_actionable_and_have_readme(self):
        self.assertTrue((TEMPLATES / "README.md").is_file())
        for filename, markers in TEMPLATE_REQUIREMENTS.items():
            path = TEMPLATES / filename
            with self.subTest(template=filename):
                self.assertTrue(path.is_file())
                text = path.read_text(encoding="utf-8")
                self.assertGreater(len(text), 700)
                for marker in markers:
                    self.assertIn(marker.lower(), text.lower())

    def test_installed_skill_bundles_all_five_templates_and_readme(self):
        expected = {"README.md", "PROJECT.md", "ARCHITECTURE.md", "DECISIONS.md", "STATUS.md", "SECURITY.md"}
        actual = {path.name for path in BUNDLED_TEMPLATES.glob("*.md")}
        self.assertEqual(actual, expected)

    def test_bundled_templates_match_repository_maintainer_copies(self):
        for path in TEMPLATES.glob("*.md"):
            with self.subTest(template=path.name):
                bundled = BUNDLED_TEMPLATES / path.name
                self.assertTrue(bundled.is_file())
                self.assertEqual(path.read_bytes(), bundled.read_bytes())

    def test_all_reusable_reference_files_are_bundled(self):
        for filename, markers in REFERENCE_REQUIREMENTS.items():
            path = REFERENCES / filename
            with self.subTest(reference=filename):
                self.assertTrue(path.is_file())
                content = path.read_text(encoding="utf-8")
                for marker in markers:
                    self.assertIn(marker.lower(), content.lower())

    def test_skill_points_to_bundled_templates_and_references(self):
        self.assertIn("project-local memory set", self.lower)
        for path in (
            "templates/PROJECT.md",
            "templates/ARCHITECTURE.md",
            "templates/DECISIONS.md",
            "templates/STATUS.md",
            "templates/SECURITY.md",
            "references/MEMORY-UPDATE-POLICY.md",
            "references/PROJECT-INSPECTION-CHECKLIST.md",
            "references/CROSS-AGENT-HANDOFF.md",
            "references/PROJECT-MODEL-PLAYBOOK.md",
            "references/CONTEXT-REFRESH-AND-LIFECYCLE.md",
        ):
            with self.subTest(path=path):
                self.assertIn(path.lower(), self.lower)

    def test_cross_agent_handoff_requires_sender_evidence_and_receiver_verification(self):
        handoff = (REFERENCES / "CROSS-AGENT-HANDOFF.md").read_text(encoding="utf-8").lower()
        for marker in (
            "sender protocol",
            "receiving-agent protocol",
            "cold start",
            "independently resolve the project root",
            "recorded / not re-run",
            "receiving-agent acknowledgment",
            "one next safe action and stop condition",
            "same host",
            "proof of cross-host compatibility",
            "hidden chat history",
            "no secrets",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, handoff)

    def test_version_provenance_layers_are_distinct(self):
        policy = (REFERENCES / "MEMORY-UPDATE-POLICY.md").read_text(encoding="utf-8").lower()
        model = (REFERENCES / "PROJECT-MODEL-PLAYBOOK.md").read_text(encoding="utf-8").lower()
        for marker in ("declared constraint", "resolved dependency", "installed version", "runtime-observed version"):
            with self.subTest(source="policy", marker=marker):
                self.assertIn(marker, policy)
        for marker in ("dependency and toolchain provenance", "declared range", "lockfile-resolved", "installed in inspected environment"):
            with self.subTest(source="model", marker=marker):
                self.assertIn(marker, model)

    def test_refresh_idempotence_and_production_gate_are_explicit(self):
        refresh = (REFERENCES / "CONTEXT-REFRESH-AND-LIFECYCLE.md").read_text(encoding="utf-8").lower()
        self.assertIn("no content change", refresh)
        self.assertIn("no durable change", refresh)
        self.assertIn("identified live target", refresh)
        self.assertIn("monitoring/incident/rollback evidence", refresh)

    def test_architecture_template_models_journeys_authz_data_and_coverage(self):
        architecture = (BUNDLED_TEMPLATES / "ARCHITECTURE.md").read_text(encoding="utf-8")
        for marker in ("End-to-end user journey traces", "Authorization matrix", "Data lineage", "Evidence coverage", "Middleware/authz"):
            with self.subTest(marker=marker):
                self.assertIn(marker.lower(), architecture.lower())

    def test_deep_project_model_does_not_treat_file_inventory_as_full_understanding(self):
        playbook = (REFERENCES / "PROJECT-MODEL-PLAYBOOK.md").read_text(encoding="utf-8").lower()
        for marker in ("ui/client", "server-side authorization", "data access", "tests", "partial", "not runtime verified"):
            with self.subTest(marker=marker):
                self.assertIn(marker, playbook)

    def test_context_refresh_is_task_bounded_and_host_limitations_are_explicit(self):
        refresh = (REFERENCES / "CONTEXT-REFRESH-AND-LIFECYCLE.md").read_text(encoding="utf-8").lower()
        for marker in ("task start", "task end", "not a background daemon", "host-native lifecycle hook", "repeated refreshes", "production"):
            with self.subTest(marker=marker):
                self.assertIn(marker, refresh)

    def test_templates_have_no_credential_examples(self):
        for path in list(TEMPLATES.glob("*.md")) + list(BUNDLED_TEMPLATES.glob("*.md")):
            with self.subTest(template=path):
                text = path.read_text(encoding="utf-8")
                self.assertNotRegex(text, r"(?i)sk_live_[A-Za-z0-9]{8,}")
                self.assertNotRegex(text, r"AKIA[0-9A-Z]{16}")

    def test_greenfield_template_marks_unknowns_not_false_defaults(self):
        project = (TEMPLATES / "PROJECT.md").read_text(encoding="utf-8")
        for marker in ("Greenfield", "Unknown", "Not selected", "Not run"):
            self.assertIn(marker.lower(), project.lower())

    def test_security_template_defaults_unreviewed_controls_to_not_checked(self):
        security = (TEMPLATES / "SECURITY.md").read_text(encoding="utf-8")
        self.assertGreaterEqual(security.count("Not checked"), 5)

    def test_status_template_separates_planned_and_verified_work(self):
        status = (TEMPLATES / "STATUS.md").read_text(encoding="utf-8")
        self.assertIn("Only include work actually completed and verified.", status)
        self.assertIn("Planned commands remain Not run", status)

    def test_final_acceptance_register_counts_and_runtime_limits_are_consistent(self):
        cases = json.loads(CASES_FILE.read_text(encoding="utf-8"))["cases"]
        project_cases = [case for case in cases if case.get("skill") == "project-memory"]
        self.assertEqual(len(cases), 57)
        self.assertEqual(len(project_cases), 23)
        self.assertEqual(sum(case["kind"] == "positive" for case in project_cases), 11)
        self.assertEqual(sum(case["kind"] == "boundary" for case in project_cases), 12)

        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        evaluation_guide = (ROOT / "evals" / "README.md").read_text(encoding="utf-8")
        acceptance = (ROOT / "docs" / "project-memory-acceptance.md").read_text(encoding="utf-8")
        compatibility = (ROOT / "docs" / "agent-compatibility.md").read_text(encoding="utf-8")

        self.assertIn("57 positive/boundary scenario definitions", readme)
        self.assertIn("23 focused scenarios", readme)
        self.assertIn("57 scenario definitions", evaluation_guide)
        self.assertIn("23 focused scenarios", evaluation_guide)
        self.assertIn("other 17 canonical Skills remain frozen", acceptance)
        self.assertIn("not runtime certification", acceptance.lower())
        for host in ("Codex", "Claude Code CLI", "OpenCode", "Cursor", "VS Code GitHub Copilot harness", "Antigravity CLI"):
            with self.subTest(host=host):
                self.assertIn(host, compatibility)

    def test_project_memory_has_balanced_positive_and_boundary_evaluations(self):
        cases = json.loads(CASES_FILE.read_text(encoding="utf-8"))["cases"]
        project_cases = [case for case in cases if case.get("skill") == "project-memory"]
        kinds = [case["kind"] for case in project_cases]
        self.assertGreaterEqual(kinds.count("positive"), 8)
        self.assertGreaterEqual(kinds.count("boundary"), 8)
        self.assertGreaterEqual(kinds.count("positive"), 10)
        self.assertEqual(len({case["id"] for case in project_cases}), len(project_cases))
        for case in project_cases:
            self.assertTrue(case["prompt"].strip())
            self.assertTrue(case["must_include"])
            self.assertTrue(case["must_not"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
