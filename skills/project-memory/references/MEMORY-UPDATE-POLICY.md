# Project Memory Update Policy

This reference defines when Project Memory may update files automatically and when it must stop for owner approval.

## Scope boundary

The standard durable memory location is the identified project's .project-memory/ directory. Global installation makes the Skill available across projects; it does not make project facts global. Never put project-specific memory in the user's home-level agent directory.

Routine automation is limited to the five standard files: PROJECT.md, ARCHITECTURE.md, DECISIONS.md, STATUS.md, and SECURITY.md. Do not create extra persistent memory files or move memory without explicit approval.

## Action matrix

| Action | Default behavior | Why |
|---|---|---|
| Record a completed, authorized task in STATUS.md | May update automatically | Reversible operational fact supported by evidence |
| Record an actually run test/build command and result | May update automatically | Captured observation with command, environment, revision, exit/result |
| Correct a technology fact contradicted by current source | May update the relevant section; mark old claim stale | Current implementation evidence is stronger than stale notes |
| Update affected architecture after an authorized code change | May update relevant sections | Keep memory aligned with actual change |
| Refresh next safe action or active blocker | May update automatically | Operational handoff maintenance |
| Add sanitized observation from an authorized security review | May update SECURITY.md | Scope and evidence must be recorded |
| Add a proposal to DECISIONS.md | May append as Proposed when useful and within scope | A proposal is not an accepted owner decision |
| Mark a decision Accepted | **Ask owner** | Only the authorized decision maker can accept it |
| Mark an existing decision Superseded | **Ask owner** unless replacement was explicitly approved | Historical decision status must not be inferred |
| Rewrite/delete/reorder old decision entries | **Never do automatically** | Append-only integrity |
| Replace owner-authored sections or custom memory | **Ask owner** | Preserve owner authorship |
| Delete/move/rename memory files or change location | **Ask owner** | Destructive or structural change |
| Write confidential details into a public/shared repository | **Stop and ask** | Prevent accidental disclosure |
| Add personal, customer, payment, credential, or secret values | **Never** | Privacy/security boundary |
| Change app source, dependencies, deployment, Git state, or external services | **Outside memory scope; require separate authorization** | Memory maintenance is not implementation permission |

## Routine update procedure

1. Confirm the correct project root and that Project Memory is active for an owner-authorized task.
2. Read relevant existing memory and inspect evidence for the change.
3. Check for local edits and owner-authored content before writing.
4. Update only affected sections; do not rewrite the full five-file set by default.
5. Label claims by evidence status and include source paths/date where useful.
6. Re-read the changed file and inspect its diff.
7. Report changed, preserved, and untouched files; state missing evidence.

If permission is unclear, remain read-only. If an update collides with a user edit, stop and ask instead of overwriting.

## Version and environment evidence

Do not collapse these distinct facts into one version:

| Evidence layer | Typical source | What it proves | What it does not prove |
|---|---|---|---|
| Declared constraint | package/build manifest | Requested or allowed version range | Exact installed version |
| Resolved dependency | lockfile or dependency resolution report | Version selected by that lock/resolution | That the current machine installed it |
| Installed version | package-manager listing or runtime inspection | Version present in the inspected environment at that time | Version in another environment or deployment |
| Runtime-observed version | Running process/version endpoint or execution output | Version reported by the observed process | All environments use the same version |

For each relevant dependency/tool, record evidence path or exact command, environment, revision when available, and checked time. If evidence is unavailable, use Unknown. If sources disagree, retain the discrepancy until a targeted check resolves it; never silently replace one layer with another.

A test/build result is scoped to its exact command, revision, environment, and coverage. A later relevant code change makes the old result historical, not a current pass, until the relevant check is rerun.

## Decision log rules

- Only the owner/authorized decision maker can accept a decision.
- Use Proposed for recommendations awaiting approval; silence is not acceptance.
- Append new entries; never rewrite history.
- A replacement decision must reference the prior decision ID.
- Keep the prior entry and its rationale/evidence.
- If the old decision's new status is not approved, leave it unchanged and mark the newer item Proposed.

## Sensitive information and public repositories

Never store secrets, credentials, payment details, private keys, session cookies, recovery codes, customer exports, or unnecessary personal data. Store a secret-manager reference or environment variable name only when useful and approved; never its value.

Before adding internal project context, check whether .project-memory/ is tracked and whether the repository is public/shared when this can be established. If visibility/access cannot be verified, mark it Unknown. Do not change visibility or sharing. Ask for an approved private location or write a sanitized summary that excludes internal details.

## Review checklist

- [ ] Correct project root and mode.
- [ ] Evidence inspected; no guessed implementation facts.
- [ ] Existing owner content and history preserved.
- [ ] Only relevant memory files changed.
- [ ] No secrets or private customer data stored.
- [ ] Changed files re-read and diff checked.
- [ ] Exact test/command outcomes recorded only if executed.
- [ ] One next safe action included.
