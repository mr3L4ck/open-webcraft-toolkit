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
- Full CI pass on the exact final branch head.
- Maintainer review of the PR diff. Merge and release are separate approvals.

## Freeze rule

Do not label Project Memory 100% runtime-certified across all six hosts without those runtime tests. Mark the development batch content-final only after dedicated tests, fixture validation, full CI, and human review of available evidence pass. Keep every unavailable or unverified item visible rather than silently waiving it.
