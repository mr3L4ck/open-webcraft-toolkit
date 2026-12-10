# Decision Log

> Append-only record of meaningful owner/project decisions. Never silently rewrite or delete accepted, rejected, or superseded entries. A correction or new direction gets a new entry that references the earlier decision.

## Recording rules
- Record a decision only after the owner/authorized decision maker accepts it.
- Use Proposed for recommendations awaiting approval.
- Use Superseded when a later decision replaces an earlier one; keep both.
- Link evidence, pull requests, issues, or design records; never copy secrets.
- Record date/time with timezone where known.

## Decision entry template

### D-YYYYMMDD-01 — Decision title
- Date/time:
- Owner/decision authority:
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

## Decision history

<!-- Append new entries below. Preserve previous entries; record corrections as a new dated entry. -->
