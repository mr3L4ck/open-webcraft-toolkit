# Decision Log

> Append-only record of meaningful owner/project decisions. Never silently rewrite or delete accepted, rejected, proposed, or superseded entries.

## Recording rules
- Record a decision as Accepted only after the owner/authorized decision maker explicitly accepts it.
- Use Proposed for recommendations awaiting approval; silence is not acceptance.
- Use Rejected only when the owner/authorized decision maker rejects the option.
- Use Superseded only after an authorized replacement decision; keep both entries.
- Corrections create a new entry referencing the earlier ID; never rewrite history to hide a mistake.
- Use a stable unique ID. Check the latest ID/date before selecting the next one; do not reuse an ID.
- Link evidence, pull requests, issues, or design records. Never copy secrets or private customer data.
- Record date/time with timezone where known. Never invent a decision date or decision maker.

## Decision entry template

### D-YYYYMMDD-01 — Decision title
- Date/time:
- Decision authority:
- Status: Proposed / Accepted / Rejected / Superseded / Withdrawn
- Area: Product / UX / Architecture / Data / Security / Operations / Business / Other
- Context/problem:
- Constraints:
- Options considered:
  1.
  2.
- Selected decision:
- Rationale/evidence:
- Consequences/trade-offs:
- Risks/follow-up:
- Revisit when:
- Related files/links:
- Supersedes decision ID:
- Superseded by decision ID:
- Approval evidence (who/when/source):

## Decision history

<!-- Append new entries below. Preserve previous entries; record corrections as a new dated entry. -->
