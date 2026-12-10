# Architecture Notes

> Describe the current system as evidenced by source/configuration. Proposed design is not implemented architecture.

## Review metadata
- Last reviewed at (ISO 8601 with timezone):
- Repository commit:
- Status: Draft / Partially verified / Verified for stated scope / Needs review
- Reviewer:
- Scope inspected:
- Areas not inspected:

## System boundary
- Purpose:
- In-scope applications/services:
- External systems:
- Actors:
- Trust boundaries:
- High-level request/data flow:

## Component inventory
| Component | Responsibility | Entry point/path | Depends on | Status (Verified/Inferred/Proposed/Unknown) |
|---|---|---|---|---|
| | | | | Unknown |

## Frontend and client
- Framework/runtime:
- Entry points and routes:
- Shared state/data fetching:
- Forms and critical journeys:
- Browser-delivered assets/configuration:
- Evidence paths:

## Backend and APIs
- Services/entry points:
- Route groups:
- Middleware/validation:
- Background jobs/queues:
- Error handling:
- Evidence paths:

## Data architecture
| Entity/store | Owner/tenant | Sensitive data | Relations | Constraints/indexes | Evidence |
|---|---|---|---|---|---|
| | Unknown | Unknown | | | |
- Data lifecycle/retention:
- Backup/restore design:
- Migration mechanism:
- Unknowns:

## Authentication and authorization
- Identity/session model:
- Roles/permissions:
- Tenant/resource ownership:
- Server-side enforcement:
- Recovery/privileged actions:
- Evidence inspected:
- Unverified areas:

Do not infer authorization from frontend routes or UI visibility.

## Integrations
| System | Purpose | Data exchanged | Credential/config name only | Failure behavior | Evidence |
|---|---|---|---|---|---|
| | | | | | |

Never record credential values.

## Deployment and runtime
- Build/runtime:
- Environments:
- Hosting:
- CI/CD:
- Configuration/secrets management:
- Health/readiness:
- Rollout/rollback:
- Evidence and unknowns:

## Diagrams
Add only diagrams that answer a concrete question. Label Verified, Inferred, Proposed, or Unknown.

```mermaid
flowchart TD
    User[User or actor] --> Unknown[Unknown until verified]
```
- Diagram evidence:
- Renderer/tool version:
- Syntax/render checked? Yes / No / Not available
- Open questions:

## Failure paths
- Dependency outage:
- Auth/authorization failure:
- Data validation/consistency failure:
- Background job failure:
- Deployment/migration failure:
- Recovery owner/procedure:

## Assumptions and unresolved questions
| Question/assumption | Classification | Impact | Evidence needed | Owner decision |
|---|---|---|---|---|
| | Unknown | | | |

## Change history
| Date | Commit | Architecture area | Evidence |
|---|---|---|---|
| | | | |
