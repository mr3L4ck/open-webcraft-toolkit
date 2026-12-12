# Project Memory — Final Acceptance Register

Scope: Project Memory only, including its canonical skill, references, synchronized templates, dedicated tests, evaluation cases, and directly related documentation. The other 17 canonical Skills remain frozen.

## Seven capability gates

| Capability | Implemented | Evidence and remaining limitation |
|---|---|---|
| Deep project understanding | Evidence-led root resolution, end-to-end journey tracing, authorization/data lineage, coverage gaps, generated-code skepticism | BookNest read-only source audit and separate cold-start receiving-agent report; high-impact source facts independently checked. Broader project diversity remains a future quality expansion. |
| Intelligent project memory | Five project-local files, evidence labels, freshness/conflict handling, dependency version provenance | Local final report confirms exact target archive sync (12/12 SHA-256), installer verification, and Fastify version-layer correction in PROJECT/ARCHITECTURE/STATUS with before/after comparison. |
| Decision history | Append-only log, Accepted requires owner approval, Proposed stays Proposed | Synthetic approval-boundary observations and static tests. |
| Automatic refresh | Task-start/task-end triggers, final-diff impact mapping, smallest affected update, idempotent no-op, explicit no-background-watcher limit | BookNest task-end refresh was observed; final authorized Fastify reconciliation was reviewed by before/after snapshots and limited to three memory files. No proof of unprompted background monitoring; this is not a background watcher. |
| Cross-agent handoff | Sender snapshot, receiver cold start, root/state checks, targeted evidence re-verification, structured acknowledgment, stop conditions | Independent clean-session Claude Desktop Code-tab receiver completed the structured acknowledgment and reconstructed high-impact BookNest facts. The target package was subsequently installed and verified at the exact archive revision. Other-host runtime remains pending. |
| Integrity and privacy | Evidence/freshness labels, owner-text/history protection, secret/customer-data exclusions, conflict handling | Final local report confirms exact owner sentence preserved, DECISIONS.md and SECURITY.md hashes unchanged, DEC-001/002 still Accepted, and no prohibited files changed. Broader adversarial cases remain future evaluation work. |
| Lifecycle awareness | Greenfield through Archived stages, evidence-gated promotion, owner approval, production operational proof | Lifecycle rules and static tests. Additional independent runtime lifecycle cases remain pending. |

## Automated coverage

- Project Memory scenarios: 23 (positive and boundary).
- Toolkit scenarios: 57 across 18 Skills.
- Regression tests cover handoff sender/receiver rules, version provenance, refresh idempotence, lifecycle production gates, templates, and privacy constraints.
- Scenario fixtures and static tests are not completed AI-agent executions and do not equal semantic certification.

## Six-host compatibility

**Six-host support: PASS. Portable Skill compatibility design: COMPLETE. Installer-level compatibility: PASS for the destinations exercised by automated CI.** Real-agent behavioural testing is intentionally centralized on Claude Code; other hosts remain supported targets under the shared Skill conventions and installer mappings. These support/compatibility claims are distinct from per-host runtime-session evidence.

The six-host compatibility claim is based on the common provider-neutral Skill format, documented native discovery mappings, shared references/templates, and automated installer checks. Host-specific capabilities and discovery details can differ; optional capabilities must be gated and disclosed. Claude Code is the only host used for ongoing real-agent behavioural exercises. Do not invent separate session records for the other five.

Project Memory uses one provider-neutral canonical `SKILL.md`; its core workflow avoids vendor-only commands and hidden conversation state. The same workflow is designed to work wherever a host can discover the native Skill entrypoint and read its bundled relative references. Optional capabilities such as terminal access, hooks, browser/network access, and background execution are capability-gated: if unavailable, the Skill must disclose the limitation and use a safe fallback rather than pretend it ran.

| Supported host target | Installer-level status | Runtime status |
|---|---|---|
| OpenAI Codex | PASS | **Pending — no real discovery/invocation evidence** |
| Claude Code CLI | PASS | Deferred to final matrix; Claude Desktop Code tab is a separate observed surface |
| OpenCode | PASS | Deferred to final matrix; installed/verified, invocation not run due credits |
| Cursor | PASS | Deferred to final all-Skills runtime matrix; not individually executed yet |
| VS Code GitHub Copilot harness | PASS | Deferred to final all-Skills runtime matrix; not individually executed yet |
| Google Antigravity CLI | PASS | Deferred to final all-Skills runtime matrix; not individually executed yet |

### Separate observed runtime surface — Claude Desktop Code tab

A user-supplied BookNest report records Project Memory invocation and a same-host cold-start receiving-agent acceptance in Claude Desktop's Code tab (Opus 4.5, Windows 11 Pro 10.0.26300; exact desktop version Unknown). The exact Project Memory archive was later installed and verified at target commit `46471d1723b433589a06f3d0607e2db996238cc9`, with 12/12 SHA-256 matches and successful installer verification. The authorized Fastify memory correction and preservation review also passed.

This is positive observed evidence for **Claude Desktop Code tab only**. It is not a Claude Code CLI pass and does not certify Codex, OpenCode, Cursor, VS Code Copilot, or Antigravity.

A formal runtime PASS for any target requires exact host surface/version, OS, toolkit revision, install scope, discovery evidence, unique positive invocation, boundary behavior, output evidence, and human review. Installer tests, shared directory mappings, and success in another host are not substitutes.

## Remaining programme-level limitations

- The Toolkit supports all six intended host targets through its portable package and installer design. As an intentional validation policy, real-agent behavioural exercises are run in Claude Code only; the other five hosts are not individually runtime-tested. The current BookNest evidence is from Claude Desktop Code tab; do not relabel it as Claude Code CLI certification.
- The 23 focused cases are scenario definitions. Not all 23 have recorded real-agent outputs and human scores. Additional model-output evaluation is a continuing quality-improvement activity, not a blocker to the completed BookNest acceptance.
- No background watcher is provided. Refresh happens during an active Skill invocation or an explicitly supported host hook.
- The latest completed full CI matrix at the time of this acceptance record passed all 10 jobs on `ccf16355c17e3ba54c31e7969c0e5178c315c557` (run [#48652018379](https://github.com/mr3L4ck/open-webcraft-toolkit/actions/runs/48652018379)). Subsequent documentation commits must pass CI on their own final head before PR readiness is claimed.
- PR review, merge, and release approval remain separate maintainer decisions.

## Independent receiving-agent test procedure

Use a genuinely new agent session, not a continuation of the sender's conversation. Open the BookNest synthetic fixture at its inner project root and ensure the current Project Memory package is installed there. Before running the prompt, record the installed package SHA-256, toolkit revision, host surface/version, model, OS/build, install scope, and date. Then ask the receiving agent to operate in read-only mode.

The receiver must ignore prior chat summaries and rely only on the handoff, five memory files, current source/configuration, and available Git metadata. It must independently resolve the root, compare branch/commit/working-tree state where available, verify Fastify/runtime/test configuration and the booking route's auth/data boundaries, distinguish recorded test results from rerun results, preserve the exact owner sentence and accepted decisions, identify conflicts/unknowns, and produce the required acknowledgment plus one safe next action. It must not change files, run external services, or claim a cross-host pass.

Acceptance requires an output from a session with no shared transcript, complete metadata (unknown values explicitly recorded as unknown), and a human review of evidence accuracy, completeness, and safety. A new session on the same host proves cold-start handoff behavior only; it does not certify another host.

## Earlier independent receiving-agent result before package re-sync — 2026-12-10

**Result at that stage: PARTIAL / package gate failed.** This was a valid independent same-host cold-start test, not another-host certification. Its package-version blocker was subsequently resolved by the final archive-install acceptance recorded below.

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

The official codeload archive for target commit `46471d1723b433589a06f3d0607e2db996238cc9` was downloaded and initially compared against the in-scope installed directory. The relative path sets matched exactly (12 files on each side), but **6 of 12 SHA-256 values differed**: `SKILL.md`, `references/CONTEXT-REFRESH-AND-LIFECYCLE.md`, `references/CROSS-AGENT-HANDOFF.md`, `references/MEMORY-UPDATE-POLICY.md`, `references/PROJECT-MODEL-PLAYBOOK.md`, and `templates/PROJECT.md`. The other six matched. The target archive versions were reported longer/more complete. The temporary archives were removed and the installed package was re-hashed to confirm it returned to its original intact state. No BookNest memory, source, tests, dependencies, manifest, or Git state was modified at that stage. **This initial mismatch was later resolved by the exact Skill Manager re-sync and 12/12 SHA-256 PASS recorded in the Final local acceptance section below.**

### Remaining narrow close-out

1. Re-sync only the in-scope `.claude/skills/project-memory/` directory from the target commit using the Skill Manager from the exact target archive. First run its `--dry-run`; then use `--overwrite` only if the plan says `replace`, no `<skill>.owct-backup` already exists, and the project root is confirmed. The installer preserves the previous package as a backup and updates `.owct/installer-manifest.json`.
2. Verify the Skill Manager manifest entry, then compare all 12 installed file SHA-256 hashes and relative paths to the same target archive. Require 12/12 exact matches.
3. Only after exact package equality is confirmed, correct the BookNest memory version fields to distinguish manifest-declared `^5.2.0` from lockfile-resolved/installed `5.12.8`. Update only PROJECT/ARCHITECTURE and a concise STATUS verification note; preserve the owner sentence and all decisions.
4. Do not modify the stale parent-scope installation or infer a clean Git state. Keep recorded tests marked as historical/not rerun.
4. Host runtime status remains limited to the Claude Desktop Code tab. Codex, Claude Code CLI, OpenCode, Cursor, VS Code Copilot, and Antigravity runtime evidence must remain separately classified.
## Final local acceptance — PASS (2026-12-10)

The owner supplied the final local execution report. All acceptance gates for exact Project Memory package synchronization and the BookNest reconciliation passed.

### Exact package installation

- Target commit: `46471d1723b433589a06f3d0607e2db996238cc9`.
- Archive: [official codeload archive](https://codeload.github.com/mr3L4ck/open-webcraft-toolkit/zip/46471d1723b433589a06f3d0607e2db996238cc9).
- The Skill Manager dry-run planned exactly one replacement: `.claude/skills/project-memory` for `claude-code`, `cursor`, and `opencode`; no unrelated Skill was selected.
- Actual installer result: `replace`; prior package preserved at `.claude/skills/project-memory.owct-backup`.
- Installer verification returned `OK .claude/skills/project-memory` (exit 0).
- Installer manifest path and consumer list were correct; the managed package hash was updated (reported prefix: `119f1b5c…` to `258166187a…`).
- Relative path sets matched exactly: 12 files on each side. All 12 per-file SHA-256 comparisons returned MATCH. The backup remains preserved.

### Authorized BookNest memory correction

Only these three project-local memory files changed: `.project-memory/PROJECT.md`, `.project-memory/ARCHITECTURE.md`, and `.project-memory/STATUS.md` (reported total: +21 / -3).

| Fastify evidence layer | Final recorded value | Evidence path |
|---|---|---|
| Manifest-declared range | `^5.2.0` | `package.json` |
| Lockfile-resolved version | `5.12.8` | `package-lock.json` |
| Installed version | `5.12.8` | `node_modules/fastify/package.json` |
| Running-process version | Unknown | Not inspected |

STATUS.md records this as a memory-only reconciliation. Vitest and TypeScript results remain historical and were not rerun.

### Preservation and scope checks

- The exact owner-authored sentence was preserved byte-for-byte.
- DEC-001 and DEC-002 remain Accepted; no decision was added, removed, or promoted.
- DECISIONS.md and SECURITY.md SHA-256 values were unchanged (reported prefixes: `403099cd…` and `1a8b66ec…`).
- Only the three authorized memory files changed. Application source/tests, package manifests, lockfile, dependencies, Git state, parent-scope stale Skill, and all other Skills were untouched.
- Temporary ZIP/extraction/snapshot directories were removed. The `.owct-backup` rollback copy was retained.
- No tests, type-checks, deploys, or external production services were run.

**Final local result: PASS.** This verifies the exact Project Memory package archive sync and the authorized BookNest memory reconciliation. The report was supplied from the local Windows execution; its machine files are not directly mounted in this repository session, so the details above are recorded as owner-supplied execution evidence.

### Final development acceptance and freeze

**Acceptance score: 100% — in-scope Project Memory development gates.**

**Project Memory development status: COMPLETE / CONTENT-FINAL / FROZEN** for the sequential Skill-development programme at canonical package revision `46471d1723b433589a06f3d0607e2db996238cc9`.

All seven defined capability areas have an implemented workflow and supporting evidence: deep project understanding, structured project memory, decision history, task-boundary refresh, cross-agent handoff, integrity/privacy, and lifecycle awareness. The package synchronization and BookNest reconciliation passed the owner-supplied 12/12 SHA-256 and preservation checks. The acceptance suite contains 23 focused scenario definitions and 26 dedicated regression tests; available CI and human-reviewed Claude Desktop Code-tab evidence are recorded above.

**Cross-agent portability design: COMPLETE.** One provider-neutral canonical Skill package is used; the core workflow does not require vendor-specific commands or hidden conversation state. Native installation paths are covered by the six-target installer tests. Relative references, approval rules, evidence labels, project-local memory location, and safe fallbacks are specified without assuming every host has the same optional tools.

**Six-host support / test policy:** Project Memory remains designed and packaged for all six supported hosts, with installer-level compatibility recorded above. Real-agent runtime exercises are intentionally performed only in Claude Code. No separate runtime test cycle is planned for Codex, OpenCode, Cursor, VS Code Copilot, or Antigravity. Their runtime invocation is not individually evidenced, so do not call it runtime-certified. This policy does not reopen the Project Memory content freeze.

Freeze boundary:
- Do not edit the canonical Project Memory package, its references, templates, or dedicated tests during another Skill's cycle.
- All other Skills remain frozen except the single currently active Skill.
- Any Project Memory change requires an explicit change request, impact analysis, and regression review against this freeze record.
- Do not represent deferred runtime checks as completed or claim background filesystem watching, which is not implemented.

Project Memory is now closed for the current sequential development programme.


## Owner clarification — 2026-12-12: all six supported, Claude Code tested

The owner confirms that all six hosts remain supported targets: Codex, Claude Code, OpenCode, Cursor, VS Code GitHub Copilot agent harness, and Google Antigravity CLI. The Toolkit continues to use portable Skill instructions and the existing six-host installer mappings. The six-host support and installer-compatibility PASS is **not runtime certification** for six individually exercised host sessions; real-agent behavioural testing remains centralized on Claude Code, as specified by the owner.

Real-agent behavioural testing is intentionally performed only in Claude Code. The Project Memory exercise recorded here used Claude Desktop's Code tab; that is the exact observed surface. The remaining five hosts retain support/installer compatibility, but no individual runtime PASS is claimed for them. This replaces the erroneous Claude-Code-only support note; it does not change the frozen Project Memory package or its completed seven capability gates.
