# Security Policy

## Reporting a vulnerability

Do not publish exploitable details in a public issue. Use GitHub's private vulnerability reporting feature when enabled. Otherwise contact maintainers privately before sharing sensitive details. Do not include secret values or customer data.

## Script behavior and scope

The repository tools have different permission boundaries:

- **Project preflight** (`scripts/project_preflight.py`) is read-only. It inventories common project indicators and selected sensitive-file names; it does not read secret values, execute project code, or contact a network.
- **Skill validation and evaluation checks** (`scripts/validate_skills.py`, `scripts/validate_skill_evals.py`) read canonical files and report structural issues.
- **Skill Manager** (`scripts/skill_manager.py`) is write-capable by design. It copies selected canonical skill folders to chosen project/user discovery directories and writes an ownership manifest under `.owct/`. Use `--dry-run` first. `--overwrite` preserves a backup; uninstall removes only unchanged managed packages. It does not download or execute skill code and makes no network requests.

Avoid concurrent install/uninstall operations against the same destination. Review the target path before writing.

## Scope

The toolkit is not a security scanner or penetration-testing framework. Skills provide review workflows; actual access and actions depend on the host agent's tools and permissions. Live testing requires explicit authorization and a defined scope.

## Safe-use policy

- Only test systems you own or are explicitly authorized to assess.
- No stealth, persistence, credential theft, data exfiltration, destructive testing, or denial-of-service activity.
- Define scope before live target testing.
- Redact secrets and personal data from logs and reports.
- Ask before production changes, migrations, credential rotation, external scans, paid-resource provisioning, or publishing.
