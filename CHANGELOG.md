# Changelog

## 0.3.0-preview - Universal Skill Manager, orchestration, and quality gates

- Added a provider-neutral Skill Manager for six selected agent targets.
- Added project/user install scopes, list, dry-run, install, verify, and guarded uninstall.
- Added staged installation, integrity hashes, preserved overwrite backups, rollback, and an ownership manifest.
- Added shared-discovery consumer tracking and symlink/path-traversal protection.
- Expanded Skill validation with portable frontmatter fields and authoring-contract checks.
- Added positive and boundary evaluation scenarios for all 18 skills (36 scenarios) and a static fixture validator.
- Added an executable provider-neutral plan generator for one, selected, or all skills, with sequential hand-offs or combined workflows.
- Added a no-terminal start prompt for non-technical users.
- Added a local workflow runner with persistent progress, scoped approval gates, blockers, recovery/resume, skip reasons, and Markdown hand-off reports. It records operator-entered state and does not execute or verify AI-agent work.
- Hardened workflow-state schema validation and rejection of symlinked state paths; corrected temporary-skill test isolation and added regressions.
- Added a recorded-output evaluator with literal phrase screening and human-review metadata; it does not claim semantic grading.
- Added regression tests for orchestration and recorded-output evaluation; total suite count is verified by CI.
- CI tests Ubuntu and Windows on Python 3.11-3.14, plus macOS on Python 3.13. Every job runs skill/evaluation validation, unit tests, installer and orchestrator smoke checks (including approval and recovery paths), evaluator CLI checks, and Python syntax compilation. A required aggregate gate fails unless the complete matrix succeeds.
- Refined the four foundational design, security, branding, and naming skills and added dependency-aware orchestration/approval guidance.
- Live skill discovery/invocation still requires runtime tests in the six supported agent applications; do not infer this from installer/CI checks.

## 0.2.0 - Expanded lifecycle toolkit

- Expanded from 8 to 18 independent skills.
- Added UX/accessibility, QA, SEO/GEO, performance, backend/database, DevOps, analytics, SaaS monetization, API documentation, and maintenance/monitoring skills.
- Updated lifecycle orchestration and documentation.

## 0.1.0 - Initial scaffold

- Added eight modular skill definitions.
- Added orchestrator workflow and project-memory templates.
- Added local skill validator and read-only project preflight.
- Added GitHub Actions validation workflow.
