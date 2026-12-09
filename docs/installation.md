# Installation

## Beginner: GitHub website (no terminal)

1. Open the [Skill Catalog](../skills/README.md).
2. Choose a skill and open \`SKILL.md\`.
3. Copy its instructions into your AI agent and describe your task.
4. Ask the agent to inspect your project and propose a plan first.

For multiple or all skills, copy the [Orchestrator Start Prompt](../orchestrator/START-PROMPT.md). Download the repository with **Code → Download ZIP** if your agent needs local project files.

## Automatic installation

Python 3.11+ is recommended; only the standard library is required.

\`\`\`bash
python scripts/skill_manager.py list
python scripts/skill_manager.py hosts
python scripts/skill_manager.py install --host codex claude-code --skills all --dry-run
python scripts/skill_manager.py install --host codex claude-code --skills all
python scripts/skill_manager.py verify
\`\`\`

Use \`--scope user\` for user-level installation or \`--project /path/to/project\` for an existing project. Read [Skill Manager docs](skill-manager.md) before overwrite/uninstall.

## Orchestration

\`\`\`bash
python scripts/orchestrator.py list
python scripts/orchestrator.py plan --task "Audit this web app" --skills security-auditor
python scripts/orchestrator.py plan --task "Prepare for launch" --all --mode combined --output owct-plan.md
\`\`\`

Sequential mode creates separate hand-offs; combined mode creates one coordinated plan. The chosen agent performs the work. The plan generator itself does not call a model or modify the target project.

## Workflow progress and approvals

\`\`\`bash
python scripts/workflow_runner.py init --task "Prepare my SaaS for launch" --all
python scripts/workflow_runner.py status
python scripts/workflow_runner.py next
python scripts/workflow_runner.py start --skill project-memory
python scripts/workflow_runner.py complete --skill project-memory --summary "Baseline inspected" --handoff "Verified stack and open questions"
python scripts/workflow_runner.py report --output workflow-report.md
\`\`\`

Use \`require-approval\`, \`approve\`, \`block\`, \`resume\`, and \`skip\` for explicit gates and recovery. The runner records operator-entered state; it does not verify agent work. See [Workflow Runner guide](workflow-runner.md).

## Validation

\`\`\`bash
python scripts/validate_skills.py
python scripts/validate_skill_evals.py
python -m unittest discover -s tests -v
python scripts/project_preflight.py /path/to/project
\`\`\`

Compatibility depends on host version and permissions. Installing skills does not grant browser, terminal, image, network, or deployment access.
