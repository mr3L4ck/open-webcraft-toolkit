"""Tests for provider-neutral skill plan generation."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import orchestrator


class OrchestratorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.skills = Path(self.temp.name) / "skills"
        self.skills.mkdir()
        for name in ("project-memory", "security-auditor", "ux-accessibility-auditor"):
            folder = self.skills / name
            folder.mkdir()
            (folder / "SKILL.md").write_text("# {}\n\nInstructions.\n".format(name), encoding="utf-8")

    def test_discovers_skill_packages(self):
        self.assertEqual(set(orchestrator.discover_skills(self.skills)),
                         {"project-memory", "security-auditor", "ux-accessibility-auditor"})

    def test_sequential_plan_orders_dependencies(self):
        result = orchestrator.build_plan("Review this app",
            ["ux-accessibility-auditor", "security-auditor", "project-memory"],
            skills_dir=self.skills, mode="sequential")
        self.assertLess(result.index("#### Step 1 — Project Memory"),
                        result.index("#### Step 2 — Ux Accessibility Auditor"))
        self.assertLess(result.index("#### Step 2 — Ux Accessibility Auditor"),
                        result.index("#### Step 3 — Security Auditor"))
        self.assertIn("Sequential hand-offs", result)

    def test_combined_plan_includes_all_selected_skills(self):
        result = orchestrator.build_plan("Build a site", list(orchestrator.discover_skills(self.skills)),
                                         skills_dir=self.skills, mode="combined")
        for name in ("project-memory", "security-auditor", "ux-accessibility-auditor"):
            self.assertIn("skills/{}/SKILL.md".format(name), result)
        self.assertIn("One coordinated workflow", result)
        self.assertIn("do not run dependent or conflicting edits in parallel", result)

    def test_unknown_skill_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "unknown skill"):
            orchestrator.build_plan("Task", ["not-a-skill"], skills_dir=self.skills)

    def test_empty_task_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "must not be empty"):
            orchestrator.build_plan("  ", ["project-memory"], skills_dir=self.skills)

    def test_all_eighteen_repository_skills_plan_in_both_modes(self):
        repository_skills = Path(__file__).resolve().parents[1] / "skills"
        available = orchestrator.discover_skills(repository_skills)
        self.assertEqual(len(available), 18)

        sequential = orchestrator.build_plan(
            "Prepare the complete website lifecycle",
            list(available),
            skills_dir=repository_skills,
            mode="sequential",
        )
        combined = orchestrator.build_plan(
            "Prepare the complete website lifecycle",
            list(available),
            skills_dir=repository_skills,
            mode="combined",
        )
        for skill_id in available:
            self.assertIn("skills/{}/SKILL.md".format(skill_id), sequential)
            self.assertIn("skills/{}/SKILL.md".format(skill_id), combined)
        self.assertEqual(sequential.count("#### Step "), 18)
        self.assertIn("One coordinated workflow", combined)

    def test_symlinked_skill_package_is_rejected(self):
        outside = Path(self.temp.name) / "outside"
        outside.mkdir()
        (outside / "SKILL.md").write_text("# external", encoding="utf-8")
        link = self.skills / "linked-skill"
        try:
            link.symlink_to(outside, target_is_directory=True)
        except (OSError, NotImplementedError) as exc:
            self.skipTest("Symlinks unavailable: " + str(exc))
        with self.assertRaisesRegex(ValueError, "symlink"):
            orchestrator.discover_skills(self.skills)


if __name__ == "__main__":
    unittest.main(verbosity=2)
