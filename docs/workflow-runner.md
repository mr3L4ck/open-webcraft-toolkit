# Workflow Runner

The Workflow Runner adds local progress tracking to the Orchestrator. It records the chosen skills, sequential stage order, approval decisions, status, blockers, recovery, and hand-offs in a JSON file.

It uses only the Python standard library, works offline, and never calls an AI model or agent API. The selected host agent performs each skill. The runner records progress entered by the operator; it does not independently verify that a claimed task was completed.

## Start a workflow

Create a workflow from one, selected, or all skills:

\`\`\`bash
python scripts/workflow_runner.py init --task "Prepare my SaaS for launch" --skills security-auditor automated-qa-testing devops-deployment-engineer
python scripts/workflow_runner.py init --task "Review my whole website" --all --mode combined
\`\`\`

Default state file: \`.owct/active-workflow.json\` (ignored by Git). To select another location, add \`--state path/to/workflow.json\`. Use \`--force\` only to intentionally replace an existing state.

## Track progress

\`\`\`bash
python scripts/workflow_runner.py status
python scripts/workflow_runner.py next
python scripts/workflow_runner.py start --skill project-memory
python scripts/workflow_runner.py complete --skill project-memory --summary "Baseline inspected" --handoff "Verified stack and open questions"
\`\`\`

Steps must be started and completed in order. A skipped step requires a reason and counts as a completed hand-off; use this only when the selected skill is genuinely irrelevant.

## Approval, blocker, and recovery

Before a risky step, record a gate:

\`\`\`bash
python scripts/workflow_runner.py require-approval --skill devops-deployment-engineer --reason "Production deployment changes"
python scripts/workflow_runner.py approve --skill devops-deployment-engineer --scope "Staging deployment only" --note "Approved by project owner"
\`\`\`

An approval applies only to the scope written in that state file. It is not blanket permission for unrelated actions. The agent must still request fresh approval if the action exceeds scope.

Record a blocker and resume after it is resolved:

\`\`\`bash
python scripts/workflow_runner.py block --skill security-auditor --reason "Authorized test environment is not available"
python scripts/workflow_runner.py resume --skill security-auditor --note "Approved staging environment is ready"
\`\`\`

## Report

\`\`\`bash
python scripts/workflow_runner.py report --output workflow-report.md
\`\`\`

Use \`--force\` only when replacing an existing report. The report includes skill status, approvals, summaries, hand-offs, and event history. Keep secrets and sensitive customer data out of state files and reports.
