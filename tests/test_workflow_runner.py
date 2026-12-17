"""Tests for workflow state, approvals, recovery, and hand-offs."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import workflow_runner as runner


class WorkflowRunnerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        # macOS exposes the system temporary directory through /var -> /private/var.
        # Use its canonical path so the symlink guard tests only explicit test-created links.
        self.root = Path(self.temp.name).resolve()
        self.skills = self.root / "skills"
        self.skills.mkdir()
        for name in ("project-memory", "security-auditor", "devops-deployment-engineer"):
            folder = self.skills / name
            folder.mkdir()
            (folder / "SKILL.md").write_text("# Skill\n", encoding="utf-8")
        self.state_path = self.root / ".owct" / "workflow.json"
        self.original = runner.SKILLS_DIR
        runner.SKILLS_DIR = self.skills
        self.addCleanup(setattr, runner, "SKILLS_DIR", self.original)

    def create(self):
        data = runner.create_workflow("Prepare a web app", [
            "project-memory", "security-auditor", "devops-deployment-engineer"
        ])
        runner.persist(self.state_path, data)
        return runner.read_state(self.state_path)

    def test_workflow_initializes_and_persists(self):
        state = self.create()
        self.assertEqual(state["status"], "planned")
        self.assertEqual(len(state["skills"]), 3)
        self.assertTrue(self.state_path.is_file())

    def test_sequence_requires_prior_step_completion(self):
        state = self.create()
        with self.assertRaisesRegex(ValueError, "complete or skip prior"):
            runner.start_step(state, "security-auditor")

    def test_start_complete_and_handoff(self):
        state = self.create()
        runner.start_step(state, "project-memory")
        runner.complete_step(state, "project-memory", "Baseline inspected", "Verified stack details")
        runner.start_step(state, "security-auditor")
        self.assertEqual(state["skills"][1]["status"], "in_progress")
        self.assertIn("Verified stack details", runner.render_report(state))

    def test_approval_gate_blocks_start_until_approved(self):
        state = self.create()
        runner.require_approval(state, "project-memory", "Production data export")
        with self.assertRaisesRegex(ValueError, "approval required"):
            runner.start_step(state, "project-memory")
        runner.approve_step(state, "project-memory", "Synthetic staging export only", "Owner approved")
        runner.start_step(state, "project-memory")
        self.assertEqual(state["skills"][0]["approval"]["status"], "approved")

    def test_block_and_resume(self):
        state = self.create()
        runner.block_step(state, "project-memory", "Waiting for access")
        self.assertEqual(runner.next_step(state)[0], "blocked")
        runner.resume_step(state, "project-memory", "Access supplied")
        self.assertEqual(runner.next_step(state)[0], "ready")

    def test_skip_records_reason_and_unblocks_sequence(self):
        state = self.create()
        runner.skip_step(state, "project-memory", "Existing verified project memory")
        self.assertEqual(runner.next_step(state)[1]["id"], "security-auditor")

    def test_completed_workflow_status(self):
        state = self.create()
        for skill in ("project-memory", "security-auditor", "devops-deployment-engineer"):
            runner.start_step(state, skill)
            runner.complete_step(state, skill, "Done")
        self.assertEqual(state["status"], "completed")
        self.assertEqual(runner.next_step(state)[0], "completed")

    def test_state_validation_rejects_duplicate_steps(self):
        state = self.create()
        state["skills"].append(dict(state["skills"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            runner.validate_state(state)

    def test_state_symlink_rejected(self):
        state = self.create()
        target = self.root / "real.json"
        target.write_text(json.dumps(state), encoding="utf-8")
        link = self.root / "link.json"
        try:
            link.symlink_to(target)
        except (OSError, NotImplementedError) as exc:
            self.skipTest("Symlink unavailable: " + str(exc))
        with self.assertRaisesRegex(ValueError, "symlink"):
            runner.read_state(link)

    def test_symlinked_parent_directory_rejected(self):
        state = self.create()
        real_dir = self.root / "real-dir"
        real_dir.mkdir()
        link_dir = self.root / "linked-dir"
        try:
            link_dir.symlink_to(real_dir, target_is_directory=True)
        except (OSError, NotImplementedError) as exc:
            self.skipTest("Symlink unavailable: " + str(exc))
        with self.assertRaisesRegex(ValueError, "symlink"):
            runner.write_state(link_dir / "state.json", state)

    def test_state_schema_rejects_out_of_order_steps(self):
        state = self.create()
        state["skills"][1]["order"] = 1
        with self.assertRaisesRegex(ValueError, "step order"):
            runner.validate_state(state)

    def test_state_schema_rejects_invalid_approval_shape(self):
        state = self.create()
        state["skills"][0]["approval"]["required"] = "yes"
        with self.assertRaisesRegex(ValueError, "approval requirement"):
            runner.validate_state(state)

    def test_create_uses_isolated_skill_directory(self):
        state = runner.create_workflow(
            "Use only the temporary skills",
            ["project-memory", "security-auditor", "devops-deployment-engineer"],
        )
        self.assertEqual([item["id"] for item in state["skills"]], [
            "project-memory", "security-auditor", "devops-deployment-engineer"
        ])

    def test_all_eighteen_skills_complete_in_one_sequential_workflow(self):
        runner.SKILLS_DIR = self.original
        available = runner.discover_skills()
        self.assertEqual(len(available), 18)
        state = runner.create_workflow(
            "Exercise the complete toolkit workflow",
            list(available),
            mode="sequential",
        )
        self.assertEqual(len(state["skills"]), 18)

        for step in state["skills"]:
            runner.start_step(state, step["id"])
            runner.complete_step(
                state,
                step["id"],
                "Synthetic CI completion for {}".format(step["id"]),
                "Handoff recorded; no project data was modified",
            )

        self.assertEqual(state["status"], "completed")
        self.assertEqual(runner.next_step(state)[0], "completed")
        report = runner.render_report(state)
        for skill_id in available:
            self.assertIn(skill_id, report)

    def test_approval_requires_scope_and_gate(self):
        state = self.create()
        with self.assertRaisesRegex(ValueError, "no pending approval"):
            runner.approve_step(state, "project-memory", "scope")
        runner.require_approval(state, "project-memory", "production operation")
        with self.assertRaisesRegex(ValueError, "scope must not be empty"):
            runner.approve_step(state, "project-memory", "  ")


if __name__ == "__main__":
    unittest.main(verbosity=2)
