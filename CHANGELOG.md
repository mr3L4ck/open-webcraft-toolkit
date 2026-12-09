# Changelog

## 0.3.0-preview - Universal Skill Manager and quality gates

- Added a provider-neutral Skill Manager for six selected agent targets.
- Added project-level and user-level installation scopes, skill/host listing, dry-run, install, verification, and guarded uninstall.
- Added staged installation, content integrity verification, preserved overwrite backups, and rollback on failed installs.
- Added a versioned, validated manifest with atomic writes and hash-based ownership tracking.
- Added shared discovery consumer tracking for Codex, Claude Code, OpenCode, Cursor, VS Code Copilot, and Antigravity CLI.
- Added protection for modified packages, symlinked paths, path traversal, and unsupported filesystem entries.
- Expanded the skill validator to check metadata format, naming, lengths, duplicate fields, and package structure.
- Added 42+ Skill Manager regression tests and a separate validator test suite.
- Expanded CI across Linux, Windows, macOS, and Python 3.9-3.13.
- Improved README, Skill Manager, installation, and integration documentation.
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
