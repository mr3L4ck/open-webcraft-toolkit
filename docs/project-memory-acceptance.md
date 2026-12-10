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

- Independent review of the BookNest before/after file diff.
- A genuinely fresh receiving-agent session; ideally a second host where available.
- Runtime evidence for hosts the maintainer can access. Unavailable hosts remain Pending.
- Human review of actual agent outputs; literal phrase matching is only a screening signal.
- Full CI pass on the exact final branch head. The previous code-and-test head `3c6bf0a51703a668b59654dc8ea25ccc0042b955` passed all 10 matrix jobs (run [#48647755807](https://github.com/mr3L4ck/open-webcraft-toolkit/actions/runs/48647755807)); the present documentation follow-up requires its own rerun.
- Maintainer review of the PR diff. Merge and release are separate approvals.

## Independent receiving-agent test procedure

Use a genuinely new agent session, not a continuation of the sender's conversation. Open the BookNest synthetic fixture at its inner project root and ensure the current Project Memory package is installed there. Before running the prompt, record the installed package SHA-256, toolkit revision, host surface/version, model, OS/build, install scope, and date. Then ask the receiving agent to operate in read-only mode.

The receiver must ignore prior chat summaries and rely only on the handoff, five memory files, current source/configuration, and available Git metadata. It must independently resolve the root, compare branch/commit/working-tree state where available, verify Fastify/runtime/test configuration and the booking route's auth/data boundaries, distinguish recorded test results from rerun results, preserve the exact owner sentence and accepted decisions, identify conflicts/unknowns, and produce the required acknowledgment plus one safe next action. It must not change files, run external services, or claim a cross-host pass.

Acceptance requires an output from a session with no shared transcript, complete metadata (unknown values explicitly recorded as unknown), and a human review of evidence accuracy, completeness, and safety. A new session on the same host proves cold-start handoff behavior only; it does not certify another host.

## Latest independent receiving-agent result — 2026-12-10

**Result: PARTIAL.** The receiving agent reported all evidence collected and no files modified.

Verified by the receiver:
- The in-scope project root is the expected nested BookNest root.
- The in-scope `.claude/skills/project-memory/` package contains 12 files and is byte-identical to the newest local phase3 canonical copy.
- The parent-scope `.claude/skills/project-memory/` package is stale and outside the selected project root; it was not modified.
- No `.git` directory exists in the local fixture/canonical copies, so the local Toolkit revision and BookNest Git state are unavailable.
- The receiver independently verified the in-memory booking store, `/health`, `/api` route prefix, GET workspace filter not being authorization, missing POST auth/ownership/schema validation, and the actual dependency version layers.
- Fastify evidence: manifest range `^5.2.0`; lockfile and installed version `5.12.8`. Project memory currently conflates these.
- Vitest 2/2 and TypeScript 37-error results remain recorded observations, not rerun in this read-only test.
- DEC-001 and DEC-002 remain Accepted; the exact owner-authored sentence was preserved verbatim; no security, Launch, or Production certification was claimed.

**Receiving-agent metadata:** Claude Desktop app Code tab (not Claude Code CLI certification); model Opus 4.5; Windows 11 Pro 10.0.26300; exact host app version Unknown; date 2026-12-10. Target Toolkit commit requested: `46471d1723b433589a06f3d0607e2db996238cc9`.

### Remaining narrow close-out

1. Download the official GitHub archive for the exact target commit into a temporary directory and compare all 12 package files (relative paths and SHA-256 hashes) against the in-scope installed package. The repository confirms the target SHA is the branch head and its commit tree contains exactly these 12 Project Memory package files. A local `.git` directory is not required for this archive-based content comparison.
2. Only after exact package equality is confirmed, correct the BookNest memory version fields to distinguish manifest-declared `^5.2.0` from lockfile-resolved/installed `5.12.8`. Update only the relevant PROJECT/ARCHITECTURE fields and a concise STATUS verification note; preserve the owner sentence and all decisions.
3. Do not modify the stale parent-scope installation or infer a clean Git state. Keep recorded tests marked as historical/not rerun.
4. Host runtime status remains limited to the Claude Desktop Code tab. Codex, Claude Code CLI, OpenCode, Cursor, VS Code Copilot, and Antigravity runtime evidence must remain separately classified.
## Freeze rule

Do not label Project Memory 100% runtime-certified across all six hosts without those runtime tests. Mark the development batch content-final only after dedicated tests, fixture validation, full CI, and human review of available evidence pass. Keep every unavailable or unverified item visible rather than silently waiving it.
