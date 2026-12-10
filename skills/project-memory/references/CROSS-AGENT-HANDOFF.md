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

## Handoff rules
- Do not rely on hidden chat history or private agent memory.
- Do not assume the receiving agent has the same tools, permissions, credentials, environment, or working directory.
- Distinguish repository facts from machine-local observations.
- Never transfer secrets, raw customer data, or unredacted production logs.
- Preserve prior decisions and unresolved disagreements.
