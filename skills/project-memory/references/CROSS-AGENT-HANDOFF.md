# Cross-Agent Project Handoff

Use this structure in the Next-agent hand-off section of .project-memory/STATUS.md or as a one-time handoff brief when requested. Keep it self-contained and provider-neutral.

## Handoff metadata
- Prepared at (ISO 8601 with timezone):
- Project root:
- Repository:
- Branch:
- Commit:
- Working tree:
- Sending agent/tool and version:
- Receiving agent/tool (if known):
- Handoff scope:

## Project in one minute
- Product and primary users:
- Current objective:
- Current lifecycle phase:
- Key owner constraints:
- Accepted decisions relevant to this task:

## Verified current state
| Area | Current fact | Evidence path/command | Last checked | Confidence/status |
|---|---|---|---|---|
| Stack/runtime | | | | |
| Architecture | | | | |
| Data/auth boundaries | | | | |
| Tests/build | | | | |
| Deployment/operations | | | | |

## Work completed in this handoff
| Item | Changed files | Verification actually performed | Result |
|---|---|---|---|
| | | | |

Do not include work that is only planned or recommended.

## Active work and blockers
| Item | Current state | Evidence | Blocker/decision needed |
|---|---|---|---|
| | | | |

## Risks and unknowns
- Verified risks:
- Unverified assumptions:
- Areas not inspected:
- Production/external checks not performed:
- Privacy/security constraints:

## Files the receiving agent should inspect first
1.
2.
3.

## Approval boundaries
- Already approved (narrow scope):
- Approval still required:
- Actions explicitly out of scope:

## One next safe action
Describe one concrete action, expected evidence, and the condition that should stop work.

## Sender protocol

Before preparing the handoff:

1. Resolve and record the exact project root. If the repository contains nested apps or multiple plausible roots, identify the selected app boundary and its evidence.
2. Capture branch, commit, and working-tree state when Git is available. If unavailable, say so; never invent a commit or clean state.
3. Read the five memory files and inspect the current source/configuration relevant to the active task. Reconcile volatile facts rather than copying stale notes.
4. Separate completed work from planned work. For every claimed check, include the exact command, environment/revision when known, and observed result. Label recorded-but-not-rerun results as such.
5. Include one next safe action, its expected evidence, and a stop condition. State owner approvals still required.
6. Sanitize the handoff: no credentials, tokens, raw customer data, private keys, session cookies, or unredacted production logs.

## Receiving-agent protocol

A receiving agent must treat the handoff as a starting snapshot, not unquestionable truth.

1. **Cold start:** do not rely on the sender's chat transcript, hidden model memory, or private scratchpad. Read the handoff and the project's five memory files.
2. **Root check:** independently resolve the project root and compare it with the handoff. If it differs or is ambiguous, stop before writing.
3. **State check:** inspect Git branch/commit/working-tree state when available. Identify changes made after the handoff and distinguish pre-existing owner edits from sender changes. If Git is unavailable, preserve that limitation.
4. **Targeted verification:** re-open the source paths and configuration supporting high-impact or volatile claims (entry points, routes, authorization, data store, scripts, dependencies, tests, deployment). Do not re-audit unrelated areas.
5. **Check freshness:** do not carry forward test/build/runtime passes after relevant code changes. Re-run only checks that are safe, permitted, and available; otherwise label them Recorded / Not re-run.
6. **Reconcile, do not overwrite:** report conflicts between handoff, memory, and current source. Preserve owner-authored content and append-only decisions. Do not silently choose a winner when evidence is insufficient.
7. **Permission check:** confirm the next action is within the owner's authorization. A handoff is not permission to install dependencies, change architecture, deploy, contact services, or perform destructive/external actions.
8. **Acknowledge receipt:** provide the receiving-agent report below before implementation when the task is non-trivial.

## Receiving-agent acknowledgment

- Project root confirmed (or blocked):
- Handoff objective and scope understood:
- Facts independently re-verified:
- Facts accepted as sender-reported but not re-verified:
- Conflicts, stale claims, and missing evidence:
- Accepted decisions and owner constraints preserved:
- Permissions available / approvals still required:
- One next safe action and stop condition:
- Receiving agent/tool/version and verification date:

A handoff is **accepted for work** only when the root, objective, approval boundaries, current work state, blockers, and one next safe action are understood. If any of these are unclear, ask one focused question or remain read-only.

## Handoff validation

A handoff is complete only when:
- It is self-contained and has no dependency on hidden chat history.
- It distinguishes repository facts from machine-local observations.
- Completed, tested, released, and proposed work are not conflated.
- Important claims have evidence paths and freshness labels.
- The receiver has independently checked the project root and the highest-impact current facts.
- Conflicts and unverified claims remain visible.
- No secrets or unnecessary sensitive data are transferred.

A fresh session on the same host is a useful cold-start test, but it is **not** proof of cross-host compatibility. Runtime certification requires an actual receiving host to discover/read the Skill and complete the acknowledgment protocol.

## Handoff rules

- Do not rely on hidden chat history or private agent memory.
- Do not assume the receiving agent has the same tools, permissions, credentials, environment, or working directory.
- Distinguish repository facts from machine-local observations.
- Never transfer secrets, raw customer data, or unredacted production logs.
- Preserve prior decisions and unresolved disagreements.
