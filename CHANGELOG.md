# Changelog

## 0.3.0-preview - Universal Skill Manager and quality gates

- Added a provider-neutral Skill Manager for six selected agent targets.
- Added project/user install scopes, list, dry-run, install, verify, and guarded uninstall.
- Added staged installation, integrity hashes, preserved overwrite backups, rollback, and an ownership manifest.
- Added shared-discovery consumer tracking and symlink/path-traversal protection.
- Expanded Skill validation with portable frontmatter fields and authoring-contract checks.
- Added positive and boundary evaluation scenarios for all 18 skills and a static fixture validator.
- Added 46 Skill Manager tests, 21 Skill validator tests, and 8 evaluation-fixture tests.
- CI covers Linux and Windows on Python 3.11-3.14 and macOS on Python 3.13.
- Refined the four foundational design, security, branding, and naming skills and added dependency-aware orchestration/approval guidance.
- Runtime invocation has not yet been verified against all six live agent applications.

## 0.2.0 - Expanded lifecycle toolkit

- Expanded from 8 to 18 independent skills.
- Added UX/accessibility, QA, SEO/GEO, performance, backend/database, DevOps, analytics, SaaS monetization, API documentation, and maintenance/monitoring skills.
- Updated lifecycle orchestration and documentation.

## 0.1.0 - Initial scaffold

- Added eight modular skill definitions.
- Added orchestrator workflow and project-memory templates.
- Added local skill validator and read-only project preflight.
- Added GitHub Actions validation workflow.
