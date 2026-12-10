"""Static regression tests for Project Memory instructions and reusable templates."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "project-memory" / "SKILL.md"
TEMPLATES = ROOT / "templates" / "project-memory"
BUNDLED_TEMPLATES = ROOT / "skills" / "project-memory" / "templates"

REQUIRED_SECTIONS = (
    "## Mission",
    "## When to use",
    "## Scope boundaries",
    "## Operating modes",
    "## Required workflow",
    "## Evidence and source-of-truth rules",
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
    "PROJECT.md": ("Product overview", "Verified technology choices", "Unknowns and assumptions"),
    "ARCHITECTURE.md": ("Component inventory", "Authentication and authorization", "Failure paths"),
    "DECISIONS.md": ("append-only", "Decision entry template", "Supersedes decision ID"),
    "STATUS.md": ("Verification metadata", "Completed and verified", "Next-agent hand-off"),
    "SECURITY.md": ("Review metadata and authorization", "Sanitized findings", "Never paste a token"),
}


class ProjectMemoryPackageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill = SKILL.read_text(encoding="utf-8")
        cls.lower = cls.skill.lower()

    def test_skill_contains_full_operating_contract(self):
        for heading in REQUIRED_SECTIONS:
            with self.subTest(heading=heading):
                self.assertIn(heading, self.skill)

    def test_existing_greenfield_resume_and_handoff_modes_are_explicit(self):
        for phrase in (
            "Existing-project initialization",
            "Greenfield initialization",
            "Resume / hand-off",
            "Milestone / decision update",
            "cross-agent hand-off",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase.lower(), self.lower)

    def test_evidence_classes_and_conflict_precedence_are_present(self):
        for phrase in ("Verified", "Owner-stated", "Observed", "Proposed",
                       "Assumption", "Unknown", "Stale", "product intent",
                       "implemented behavior"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase.lower(), self.lower)

    def test_commands_and_test_results_must_be_observed(self):
        self.assertIn("exact commands, environment, exit status, and result", self.lower)
        self.assertIn("a suggested but unexecuted command is not a test result", self.lower)

    def test_sensitive_data_and_public_repo_risk_are_covered(self):
        for phrase in ("private keys", "customer records", "secret values",
                       "public repository", "redacted"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase.lower(), self.lower)

    def test_decision_history_is_append_oriented(self):
        self.assertIn("append-oriented", self.lower)
        self.assertIn("supersedes", self.lower)
        self.assertIn("do not silently rewrite decision history", self.lower)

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
        self.assertTrue((BUNDLED_TEMPLATES / "README.md").is_file())
        for filename in ("PROJECT.md", "ARCHITECTURE.md", "DECISIONS.md",
                         "STATUS.md", "SECURITY.md"):
            with self.subTest(template=filename):
                self.assertTrue((BUNDLED_TEMPLATES / filename).is_file())

    def test_bundled_templates_match_repository_maintainer_copies(self):
        for path in TEMPLATES.glob("*.md"):
            with self.subTest(template=path.name):
                bundled = BUNDLED_TEMPLATES / path.name
                self.assertTrue(bundled.is_file())
                self.assertEqual(path.read_bytes(), bundled.read_bytes())

    def test_skill_references_its_bundled_templates(self):
        self.assertIn("bundled resources relative to this", self.lower)
        self.assertIn("`templates/PROJECT.md`", self.skill)

    def test_templates_have_no_credential_examples(self):
        for path in TEMPLATES.glob("*.md"):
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


if __name__ == "__main__":
    unittest.main(verbosity=2)
