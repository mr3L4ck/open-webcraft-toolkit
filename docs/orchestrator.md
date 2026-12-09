# Orchestrator

The Open WebCraft Orchestrator creates a task-specific plan from one skill, a selected group, or all 18 canonical skills.

## Beginner / no-terminal route

Copy [orchestrator/START-PROMPT.md](../orchestrator/START-PROMPT.md) into your coding agent. Choose ONE, SELECTED, or ALL. Make sure the agent can read this repository or the extracted ZIP.

## Local plan generator

Python 3.11+; standard library only.

\`\`\`bash
python scripts/orchestrator.py list
python scripts/orchestrator.py plan --task "Review my SaaS login flow" --skills security-auditor
python scripts/orchestrator.py plan --task "Prepare my SaaS for launch" --skills security-auditor automated-qa-testing devops-deployment-engineer --mode combined
python scripts/orchestrator.py plan --task "Plan my complete website" --all --mode combined --output owct-plan.md
\`\`\`

Sequential mode (default) creates separate skill hand-offs. Combined mode creates one coordinated plan while respecting dependencies and approval gates. It does not mean conflicting edits should run simultaneously.

The optional output directory must already exist. Existing output files are protected unless \`--force\` is supplied. Without \`--output\`, the Markdown plan prints to stdout.

## Boundaries

- Discovers canonical skill folders, validates IDs, and applies stable lifecycle order.
- Produces a plan referencing the selected SKILL.md files.
- Does not call model APIs, launch agents, run background jobs, or edit the user's project.
- The chosen agent executes using its own tools, model, permissions, and context window. Use sequential mode/batches if all 18 do not fit.
- Skills remain independently usable without the Orchestrator.
