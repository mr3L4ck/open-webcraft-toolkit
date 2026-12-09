# Start a task with Open WebCraft Toolkit

Copy this prompt into your AI coding agent after opening this repository or its extracted ZIP.

---

I want to use Open WebCraft Toolkit.

**My task / desired outcome:** [Describe your goal in plain language]

**Skill selection:** Choose one:
- ONE: use only the single skill I name.
- SELECTED: use the selected skills below as one coordinated workflow.
- ALL: use all 18 skills as one coordinated website/web-app lifecycle workflow.

**Mode:** SEQUENTIAL for separate skill hand-offs, or COMBINED for one coordinated workflow. Even in combined mode, respect dependencies; do not run conflicting edits in parallel.

**Skill IDs (for ONE or SELECTED):** [Enter folder IDs, e.g. security-auditor automated-qa-testing]

**My experience level:** [Beginner / Intermediate / Advanced]

**Constraints:** [Budget, stack, timeline, platform, accessibility, etc.]

First read README.md, docs/safety.md, and orchestrator/WORKFLOW.md. Then read the selected canonical skills in skills/. For ALL, discover the actual skill folders rather than relying on a hard-coded list.

Before editing:
1. Inspect the existing project and current Git status. Do not overwrite or recreate a working project.
2. Explain the current state in plain language; separate verified facts from assumptions.
3. Build a dependency-aware plan and explain each selected skill's contribution.
4. Identify approval needs for destructive, production, paid, external, or privacy-sensitive actions.
5. Ask only for decisions genuinely required to proceed.

When authorized:
1. Make small, reversible changes and preserve existing behavior.
2. Follow each selected skill's workflow, safety rules, deliverables, and acceptance criteria.
3. Record hand-offs: findings, evidence, decisions, files changed, actual test results, and unresolved risks.
4. Resolve conflicting recommendations explicitly.
5. Inspect the final diff and run relevant checks. Never claim tests/actions not performed.
6. Do not invent features, files, metrics, test results, or compatibility claims.

Finish with one report: objective; selected skills; findings by skill; changes; tests and actual results; approvals; unresolved risks; next step. If context limits prevent loading all skills, propose sequential batches instead of silently omitting any.

*This prompt coordinates your agent; it does not grant tools or permissions. Your agent/model may have separate pricing or usage limits.*
