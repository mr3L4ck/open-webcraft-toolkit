# Architecture Notes

> Describe the current system as evidenced by source/configuration. Proposed design is not implemented architecture.

## Review metadata
- Last reviewed at (ISO 8601 with timezone):
- Repository commit:
- Status: Draft / Partially verified / Verified for stated scope / Needs review
- Reviewer/agent:
- Scope inspected:
- Areas not inspected:

## System boundary
- Product/system purpose:
- In-scope applications/services:
- External systems:
- Actors:
- Trust boundaries:
- High-level request/data flow:
- Evidence paths:

## Component inventory
| Component | Responsibility | Entry point/path | Depends on | State (Verified/Inferred/Proposed/Unknown) | Evidence |
|---|---|---|---|---|---|
| | | | | Unknown | |

## Frontend and client
- Framework/runtime:
- Entry points and routes:
- Shared components/design system:
- State/data fetching:
- Forms and critical journeys:
- Browser-delivered assets/configuration:
- Loading/empty/error behavior:
- Evidence paths and uninspected areas:

## Backend and APIs
| Service/route group | Method/path | Handler/entry point | Auth/permission | Validation/errors | Evidence/status |
|---|---|---|---|---|---|
| | | | Unknown | | |
- Middleware:
- Background jobs/queues:
- External callbacks/webhooks:
- Error handling:
- Evidence paths:

## Data architecture
| Entity/store | Owner/tenant | Sensitive data | Relations | Constraints/indexes | Evidence/status |
|---|---|---|---|---|---|
| | Unknown | Unknown | | | |
- Data lifecycle/retention:
- Backup/restore design:
- Migration mechanism:
- Consistency/transaction boundaries:
- Unknowns:

## Authentication and authorization
- Identity/session model:
- Roles/permissions:
- Tenant/resource ownership:
- Server-side enforcement:
- Recovery/privileged actions:
- Evidence inspected:
- Unverified areas:

Do not infer authorization from frontend routes, UI visibility, request parameters, or a workspace ID filter alone.

## Integrations
| System | Purpose | Data exchanged | Credential/config name only | Failure behavior | Evidence/status |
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

~~~mermaid
flowchart TD
    User[User or actor] --> Unknown[Unknown until verified]
~~~

- Diagram purpose/evidence:
- Renderer/tool version:
- Syntax/render checked? Yes / No / Not available
- Open questions:

## Failure paths and recovery
| Failure mode | User/system impact | Detection | Recovery owner/procedure | Evidence/status |
|---|---|---|---|---|
| Dependency outage | | | | Unknown |
| Auth/authorization failure | | | | Unknown |
| Data validation/consistency failure | | | | Unknown |
| Background job failure | | | | Unknown |
| Deployment/migration failure | | | | Unknown |

## Assumptions and unresolved questions
| Question/assumption | Classification | Impact | Evidence needed | Owner decision |
|---|---|---|---|---|
| | Unknown | | | |

## Change history
| Date | Commit | Architecture area | Evidence | Status |
|---|---|---|---|---|
| | | | | |
