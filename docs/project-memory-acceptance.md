# Project Memory — Final Acceptance Register

Scope: Project Memory only, including its canonical skill, references, synchronized templates, dedicated tests, evaluation cases, and directly related documentation. The other 17 canonical Skills remain frozen.

## Seven capability gates

| Capability | Implemented | Evidence and remaining limitation |
|---|---|---|
| Deep project understanding | Evidence-led root resolution, end-to-end journey tracing, authorization/data lineage, coverage gaps, generated-code skepticism | BookNest source audit observed in Claude Desktop Code tab. Broader framework/project diversity remains desirable. |
| Intelligent project memory | Five project-local files, evidence labels, freshness/conflict handling, dependency version provenance | BookNest reconciliation report and static tests. Exact independent before/after diff review remains outstanding. |
| Decision history | Append-only log, Accepted requires owner approval, Proposed stays Proposed | Synthetic approval-boundary observations and static tests. |
| Automatic refresh | Task-start/task-end triggers, final-diff impact mapping, smallest affected update, idempotent no-op, explicit no-background-watcher limit | BookNest task-end refresh observed. No proof of unprompted background monitoring; exact independent diff review remains outstanding. |
| Cross-agent handoff | Sender snapshot, receiver cold start, root/state checks, targeted evidence re-verification, structured acknowledgment, stop conditions | Protocol and regression test implemented. Existing handoff run repeated the same-session test, so independent fresh-session/other-host acceptance is still pending. |
| Integrity and privacy | Evidence/freshness labels, owner-text/history protection, secret/customer-data exclusions, conflict handling | Synthetic privacy/approval boundaries and BookNest report. Broader adversarial runtime coverage remains pending. |
| Lifecycle awareness | Greenfield through Archived stages, evidence-gated promotion, owner approval, production operational proof | Lifecycle rules and static tests. Additional independent runtime lifecycle cases remain pending. |

## Automated coverage

- Project Memory scenarios: 23 (positive and boundary).
- Toolkit scenarios: 57 across 18 Skills.
- Regression tests cover handoff sender/receiver rules, version provenance, refresh idempotence, lifecycle production gates, templates, and privacy constraints.
- Scenario fixtures and static tests are not completed AI-agent executions and do not equal semantic certification.

## Six-host compatibility

All six targets have installer-level path/safety coverage and documented discovery mappings. This is not runtime certification.

| Host | Installer-level status | Runtime status |
|---|---|---|
| Codex | Tested | Pending |
| Claude Code CLI | Tested | Pending; Claude Desktop Code tab is a separate surface |
| OpenCode | Tested | Installed, but previous invocation was not run because credits were unavailable |
| Cursor | Tested | Pending |
| VS Code Copilot harness | Tested | Pending |
| Antigravity CLI | Tested | Pending |

A formal runtime pass needs exact host surface/version, OS, toolkit revision, install scope, discovery evidence, invocation output, positive and boundary behavior, and human review.

## External acceptance still required

- Compare the in-scope installed package against the official codeload archive for target commit `46471d1723b433589a06f3d0607e2db996238cc9` using relative paths and SHA-256. A local `.git` directory is not needed; GitHub confirms the commit tree contains 12 Project Memory package files and the Project Memory subtree is unchanged through the later branch head.
- Apply the narrowly scoped BookNest Fastify version correction to PROJECT/ARCHITECTURE/STATUS after the archive comparison passes. Preserve the owner sentence; do not touch DECISIONS/SECURITY, tests, or source code.
- Review the exact memory change diff if a usable before-image/Git baseline exists. If not, state that limitation rather than claiming an independent before/after diff.
- Runtime evidence for hosts the maintainer can access. Unavailable hosts remain Pending.
- Human review of actual agent outputs; literal phrase matching is only a screening signal.
- Full CI pass on the exact final branch head. The latest completed full matrix [run #48652018379](https://github.com/mr3L4ck/open-webcraft-toolkit/actions/runs/48652018379) passed all 10 jobs on `ccf16355c17e3ba54c31e7969c0e5178c315c557`; rerun after this acceptance-register update.
- Maintainer review of the PR diff. Merge and release are separate approvals.

## Independent receiving-agent test procedure

Use a genuinely new agent session, not a continuation of the sender's conversation. Open the BookNest synthetic fixture at its inner project root and ensure the current Project Memory package is installed there. Before running the prompt, record the installed package SHA-256, toolkit revision, host surface/version, model, OS/build, install scope, and date. Then ask the receiving agent to operate in read-only mode.

The receiver must ignore prior chat summaries and rely only on the handoff, five memory files, current source/configuration, and available Git metadata. It must independently resolve the root, compare branch/commit/working-tree state where available, verify Fastify/runtime/test configuration and the booking route's auth/data boundaries, distinguish recorded test results from rerun results, preserve the exact owner sentence and accepted decisions, identify conflicts/unknowns, and produce the required acknowledgment plus one safe next action. It must not change files, run external services, or claim a cross-host pass.

Acceptance requires an output from a session with no shared transcript, complete metadata (unknown values explicitly recorded as unknown), and a human review of evidence accuracy, completeness, and safety. A new session on the same host proves cold-start handoff behavior only; it does not certify another host.

## Latest independent receiving-agent result — 2026-12-10

**Result: PARTIAL / package gate failed.** The receiving agent reported all evidence collected and no files modified. This is a valid independent same-host cold-start test; it is not another-host certification.

Verified by the receiver:
- The in-scope project root is the expected nested BookNest root.
- The in-scope `.claude/skills/project-memory/` package contains 12 files and is byte-identical to the newest local phase3 canonical copy, but is **not** byte-identical to target commit `46471d1723b433589a06f3d0607e2db996238cc9`.
- The parent-scope `.claude/skills/project-memory/` package is stale and outside the selected project root; it was not modified.
- No `.git` directory exists in the local fixture/canonical copies, so the local Toolkit revision and BookNest Git state are unavailable.
- The receiver independently verified the in-memory booking store, `/health`, `/api` route prefix, GET workspace filter not being authorization, missing POST auth/ownership/schema validation, and the actual dependency version layers.
- Fastify evidence: manifest range `^5.2.0`; lockfile and installed version `5.12.8`. Project memory currently conflates these.
- Vitest 2/2 and TypeScript 37-error results remain recorded observations, not rerun in this read-only test.
- DEC-001 and DEC-002 remain Accepted; the exact owner-authored sentence was preserved verbatim; no security, Launch, or Production certification was claimed.

**Receiving-agent metadata:** Claude Desktop app Code tab (not Claude Code CLI certification); model Opus 4.5; Windows 11 Pro 10.0.26300; exact host app version Unknown; date 2026-12-10. Target Toolkit commit requested: `46471d1723b433589a06f3d0607e2db996238cc9`.

### Exact archive comparison — failed on 2026-12-10

The official codeload archive for target commit `46471d1723b433589a06f3d0607e2db996238cc9` was downloaded and compared against the in-scope installed directory. The relative path sets matched exactly (12 files on each side), but **6 of 12 SHA-256 values differed**: `SKILL.md`, `references/CONTEXT-REFRESH-AND-LIFECYCLE.md`, `references/CROSS-AGENT-HANDOFF.md`, `references/MEMORY-UPDATE-POLICY.md`, `references/PROJECT-MODEL-PLAYBOOK.md`, and `templates/PROJECT.md`. The other six matched. The target archive versions were reported longer/more complete. The temporary archives were removed and the installed package was re-hashed to confirm it returned to its original intact state. No BookNest memory, source, tests, dependencies, manifest, or Git state was modified.

### Remaining narrow close-out

1. Re-sync only the in-scope `.claude/skills/project-memory/` directory from the target commit using the Skill Manager from the exact target archive. First run its `--dry-run`; then use `--overwrite` only if the plan says `replace`, no `<skill>.owct-backup` already exists, and the project root is confirmed. The installer preserves the previous package as a backup and updates `.owct/installer-manifest.json`.
2. Verify the Skill Manager manifest entry, then compare all 12 installed file SHA-256 hashes and relative paths to the same target archive. Require 12/12 exact matches.
3. Only after exact package equality is confirmed, correct the BookNest memory version fields to distinguish manifest-declared `^5.2.0` from lockfile-resolved/installed `5.12.8`. Update only PROJECT/ARCHITECTURE and a concise STATUS verification note; preserve the owner sentence and all decisions.
4. Do not modify the stale parent-scope installation or infer a clean Git state. Keep recorded tests marked as historical/not rerun.
4. Host runtime status remains limited to the Claude Desktop Code tab. Codex, Claude Code CLI, OpenCode, Cursor, VS Code Copilot, and Antigravity runtime evidence must remain separately classified.
## Freeze rule

Do not label Project Memory 100% runtime-certified across all six hosts without those runtime tests. Mark the development batch content-final only after dedicated tests, fixture validation, full CI, and human review of available evidence pass. Keep every unavailable or unverified item visible rather than silently waiving it.
