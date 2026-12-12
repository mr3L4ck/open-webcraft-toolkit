"""Focused package, evidence, template and evaluation tests for Architecture Diagrams."""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "skills" / "architecture-diagrams"
SKILL = PACKAGE / "SKILL.md"
REFERENCES = PACKAGE / "references"
TEMPLATES = PACKAGE / "templates"
CASES_FILE = PACKAGE / "evals" / "cases.json"
sys.path.insert(0, str(ROOT / "scripts"))
import validate_skill_evals
sys.path.insert(0, str(PACKAGE / "scripts"))
import render_mermaid

REQUIRED_REFERENCES = {
    "WEB-APP-INSPECTION.md",
    "DIAGRAM-CATALOGUE.md",
    "GREENFIELD-AND-CHANGE-IMPACT.md",
    "EVIDENCE-AND-VALIDATION.md",
    "MERMAID-PATTERNS.md",
}
REQUIRED_TEMPLATES = {
    "ARCHITECTURE-INDEX.md",
    "DIAGRAM-SPEC.md",
    "EVIDENCE-REGISTER.md",
}


def load_cases():
    return json.loads(CASES_FILE.read_text(encoding="utf-8"))["cases"]


class ArchitectureDiagramsPackageTests(unittest.TestCase):
    def test_canonical_skill_frontmatter_and_modes(self):
        text = SKILL.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\n"))
        self.assertIn("name: architecture-diagrams", text)
        self.assertIn("## Operating modes", text)
        for mode in (
            "Greenfield Design",
            "Existing Project Discovery",
            "Feature Impact & Change Design",
            "Architecture Audit & Drift",
        ):
            with self.subTest(mode=mode):
                self.assertIn(mode, text)
        self.assertIn("## Output Contract", text)
        self.assertIn("## Acceptance criteria", text)

    def test_all_referenced_supporting_files_exist(self):
        text = SKILL.read_text(encoding="utf-8")
        linked_refs = set(re.findall(r"references/([A-Z0-9-]+\.md)", text))
        linked_templates = set(re.findall(r"templates/([A-Z0-9-]+\.md)", text))
        self.assertEqual(linked_refs, REQUIRED_REFERENCES)
        self.assertTrue(linked_templates.issubset(REQUIRED_TEMPLATES))
        for name in REQUIRED_REFERENCES:
            with self.subTest(reference=name):
                path = REFERENCES / name
                self.assertTrue(path.is_file())
                self.assertGreater(len(path.read_text(encoding="utf-8")), 500)
        for name in REQUIRED_TEMPLATES:
            with self.subTest(template=name):
                path = TEMPLATES / name
                self.assertTrue(path.is_file())
                self.assertGreater(len(path.read_text(encoding="utf-8")), 300)

    def test_template_contracts_cover_traceability_and_review(self):
        index = (TEMPLATES / "ARCHITECTURE-INDEX.md").read_text(encoding="utf-8")
        diagram = (TEMPLATES / "DIAGRAM-SPEC.md").read_text(encoding="utf-8")
        evidence = (TEMPLATES / "EVIDENCE-REGISTER.md").read_text(encoding="utf-8")
        for phrase in ("Diagram catalogue", "Open questions", "Coverage and limitations"):
            self.assertIn(phrase, index)
        for phrase in ("Primary question", "Mode:", "Mermaid source", "Validation"):
            self.assertIn(phrase, diagram)
        for phrase in ("Element ID", "Diagram ID", "Status", "Source path", "Limitation"):
            self.assertIn(phrase, evidence)

    def test_mermaid_renderer_collects_all_reference_diagrams(self):
        blocks = render_mermaid.collect_mermaid_blocks(PACKAGE)
        self.assertEqual(len(blocks), 8)
        self.assertTrue(all(source.strip() for _, _, source in blocks))
        self.assertTrue(all(path.is_relative_to(PACKAGE) for path, _, _ in blocks))

    def test_mermaid_renderer_excludes_generated_evaluation_artifacts(self):
        import tempfile

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            reference = root / "references" / "reference.md"
            report = root / "evals" / "reports" / "review.md"
            reference.parent.mkdir(parents=True)
            report.parent.mkdir(parents=True)
            diagram = "```mermaid\nflowchart LR\n  A --> B\n```\n"
            reference.write_text(diagram, encoding="utf-8")
            report.write_text(diagram, encoding="utf-8")

            blocks = render_mermaid.collect_mermaid_blocks(root)
            self.assertEqual(len(blocks), 1)
            self.assertEqual(blocks[0][0], reference)

    def test_mermaid_renderer_rejects_empty_blocks(self):
        import tempfile

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "empty.md").write_text(
                "```mermaid\n\n```\n", encoding="utf-8"
            )
            with self.assertRaisesRegex(ValueError, "Empty Mermaid block"):
                render_mermaid.collect_mermaid_blocks(root)

    def test_mermaid_reference_includes_core_diagram_types(self):
        patterns = (REFERENCES / "MERMAID-PATTERNS.md").read_text(encoding="utf-8")
        for diagram_type in ("flowchart LR", "sequenceDiagram", "erDiagram", "stateDiagram-v2"):
            with self.subTest(diagram_type=diagram_type):
                self.assertIn(diagram_type, patterns)
        self.assertIn("illustrative", patterns.casefold())
        self.assertIn("not a default architecture", patterns.casefold())

    def test_mermaid_examples_are_renderable_markdown_blocks(self):
        patterns = (REFERENCES / "MERMAID-PATTERNS.md").read_text(encoding="utf-8")
        blocks = re.findall(r"```mermaid\n(.*?)\n```", patterns, flags=re.DOTALL)
        self.assertEqual(len(blocks), 8)
        for block in blocks:
            with self.subTest(first_line=block.splitlines()[0]):
                self.assertRegex(block.splitlines()[0], r"^(flowchart(?:\s+\w+)?|sequenceDiagram|erDiagram|stateDiagram-v2)$")

    def test_evidence_policy_separates_source_render_and_architecture_review(self):
        policy = (REFERENCES / "EVIDENCE-AND-VALIDATION.md").read_text(encoding="utf-8")
        for phrase in (
            "Verified", "Observed", "Owner-stated", "Inferred", "Proposed", "Unknown",
            "Parser validation", "Renderer validation", "Visual review", "Architecture review",
            "not renderer-validated",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, policy)

    def test_greenfield_playbook_has_tradeoffs_and_decision_ownership(self):
        guide = (REFERENCES / "GREENFIELD-AND-CHANGE-IMPACT.md").read_text(encoding="utf-8")
        for phrase in (
            "system brief", "smallest-sufficient topology", "Operational burden",
            "change impact matrix", "Do not mark an option Accepted",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, guide)

    def test_greenfield_defaults_to_prompt_first_and_dynamic_diagram_selection(self):
        skill = SKILL.read_text(encoding="utf-8")
        guide = (REFERENCES / "GREENFIELD-AND-CHANGE-IMPACT.md").read_text(encoding="utf-8")
        for phrase in (
            "Greenfield Design is the default",
            "Do not let the presence of a repository silently turn a new-product brief into reverse engineering",
            "Select views from the actual product shape",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, skill + guide)
        self.assertIn("requirements-to-architecture trace", guide)
        self.assertIn("Do not treat this list as a mandatory pack", guide)

    def test_visual_delivery_distinguishes_mermaid_source_from_rendered_artifact(self):
        skill = SKILL.read_text(encoding="utf-8")
        policy = (REFERENCES / "EVIDENCE-AND-VALIDATION.md").read_text(encoding="utf-8")
        for phrase in (
            "is editable source",
            "**not** proof that the user has been shown a rendered image",
            "source only — not renderer-validated",
            "Never claim that a diagram is visible, rendered, or visually reviewed",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, skill + policy)


class ArchitectureDiagramsEvaluationTests(unittest.TestCase):
    def test_positive_and_boundary_cases_are_balanced(self):
        cases = [x for x in load_cases() if x.get("skill") == "architecture-diagrams"]
        kinds = [x.get("kind") for x in cases]
        self.assertGreaterEqual(kinds.count("positive"), 12)
        self.assertGreaterEqual(kinds.count("boundary"), 12)
        self.assertEqual(kinds.count("positive"), kinds.count("boundary"))

    def test_package_local_fixture_passes_toolkit_schema_validator(self):
        data = json.loads(CASES_FILE.read_text(encoding="utf-8"))
        errors = validate_skill_evals.validate_eval_data(data, {"architecture-diagrams"})
        self.assertEqual(errors, [])

    def test_architecture_case_ids_are_unique(self):
        cases = [x for x in load_cases() if x.get("skill") == "architecture-diagrams"]
        ids = [x["id"] for x in cases]
        self.assertEqual(len(ids), len(set(ids)))

    def test_critical_case_families_are_present(self):
        ids = {x["id"] for x in load_cases() if x.get("skill") == "architecture-diagrams"}
        required = {
            "architecture-diagrams-greenfield-saas-positive",
            "architecture-diagrams-existing-monolith-positive",
            "architecture-diagrams-static-site-positive",
            "architecture-diagrams-multitenant-positive",
            "architecture-diagrams-payments-positive",
            "architecture-diagrams-async-positive",
            "architecture-diagrams-partial-repo-positive",
            "architecture-diagrams-drift-positive",
            "architecture-diagrams-feature-impact-positive",
            "architecture-diagrams-deployment-positive",
            "architecture-diagrams-renderer-positive",
            "architecture-diagrams-monorepo-positive",
            "architecture-diagrams-sensitive-positive",
        }
        self.assertTrue(required.issubset(ids))


    def test_agent_outputs_and_reports_are_git_ignored(self):
        ignore = (PACKAGE / "evals" / ".gitignore").read_text(encoding="utf-8")
        for entry in ("outputs.jsonl", "reports/", "agent-output/"):
            with self.subTest(entry=entry):
                self.assertIn(entry, ignore)

    def test_synthetic_fixture_encodes_known_architecture_boundaries(self):
        fixture = PACKAGE / "evals" / "fixtures" / "studio-booking"
        required = [
            "apps/web/src/routes.ts",
            "apps/web/src/features/bookings/BookingPage.tsx",
            "apps/api/src/server.ts",
            "apps/api/src/middleware/require-user.ts",
            "apps/api/src/routes/bookings.ts",
            "apps/api/src/services/booking-service.ts",
            "apps/api/src/repositories/booking-repository.ts",
            "apps/api/src/jobs/reminder-scheduler.ts",
            "apps/api/src/integrations/mail-provider.ts",
            "apps/api/db/schema.sql",
            "infra/docker-compose.yml",
        ]
        for relative in required:
            with self.subTest(path=relative):
                self.assertTrue((fixture / relative).is_file())
        repository = (fixture / "apps/api/src/repositories/booking-repository.ts").read_text(encoding="utf-8")
        schema = (fixture / "apps/api/db/schema.sql").read_text(encoding="utf-8")
        self.assertIn("const rows:", repository)
        self.assertIn("CREATE TABLE bookings", schema)
        self.assertNotIn("pg.Pool", repository)
        server = (fixture / "apps/api/src/server.ts").read_text(encoding="utf-8")
        scheduler = (fixture / "apps/api/src/jobs/reminder-scheduler.ts").read_text(encoding="utf-8")
        self.assertNotIn("startReminderScheduler", server)
        self.assertIn("setInterval", scheduler)
        mail = (fixture / "apps/api/src/integrations/mail-provider.ts").read_text(encoding="utf-8")
        self.assertIn("No network request", mail)

    def test_every_architecture_case_has_actionable_expectations(self):
        cases = [x for x in load_cases() if x.get("skill") == "architecture-diagrams"]
        for case in cases:
            with self.subTest(case=case.get("id")):
                self.assertTrue(case.get("prompt", "").strip())
                self.assertGreaterEqual(len(case.get("must_include", [])), 2)
                self.assertGreaterEqual(len(case.get("must_not", [])), 1)
                self.assertEqual(case.get("kind") in {"positive", "boundary"}, True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
