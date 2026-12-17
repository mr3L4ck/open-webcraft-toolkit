# API and Backend Boundary Review

## Context
- System/source revision:
- Mode: As-Is / To-Be / Transition
- Framework/runtime:
- Database/ORM:
- Auth provider/identity source:
- Scope/environment:
- Evidence inspected:

## Operation contract
| Field | Definition |
|---|---|
| Method/operation and route/message | |
| Actor and tenant/resource scope | |
| Input schema, limits, normalization | |
| Authorization predicate | |
| Domain invariant/state transition | |
| Transaction boundary | |
| External side effects | |
| Idempotency/retry semantics | |
| Success response | |
| Stable error categories | |
| Pagination/filtering | |
| Audit/observability | |

## Access-control matrix
| Actor/role | Resource | Action | Allow condition | Denial | Enforcement evidence |
|---|---|---|---|---|---|

## Failure and retry model
| Failure | Retryable? | Idempotency | Recovery/reconciliation | Test |
|---|---|---|---|---|

## Contract compatibility
Document additive/breaking field changes, deprecation, client compatibility, and rollout assumptions.

## Findings and validation
| Finding | Evidence | Impact | Recommendation | Test |
|---|---|---|---|---|

List unverified routes, missing contracts, unresolved ownership, and focused hand-offs.
