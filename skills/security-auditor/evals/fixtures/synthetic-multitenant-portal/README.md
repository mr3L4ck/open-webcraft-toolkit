# Synthetic Multi-Tenant Web Portal Fixture

Fictional, non-deployable scenario material. It contains no real users, credentials, hosts, live endpoints or executable exploit payloads. It does not itself demonstrate a vulnerability or prove runtime behavior.

## Application shape
- Browser frontend calls a JSON API under a fictional `/api` prefix.
- Server route handlers use authentication middleware and service/repository layers.
- Roles: `owner`, `manager`, `member`.
- Tenants: `north-demo`, `south-demo`.
- Synthetic resources: customers, invoices, exports and audit events.
- An asynchronous export worker and webhook receiver belong to the app boundary.

## Synthetic identities and objects

| Identity | Tenant | Role |
|---|---|---|
| `north-owner` | `north-demo` | owner |
| `north-member` | `north-demo` | member |
| `south-owner` | `south-demo` | owner |

Objects: `north-customer-001`, `south-customer-001`, `north-invoice-001`, `south-invoice-001`.

## Security invariants
1. A user may access only resources belonging to their authenticated tenant.
2. A member cannot invoke owner-only billing or user-management operations.
3. Client-supplied `tenantId`, `role`, `ownerId` and privileged properties are never trusted without server validation.
4. Export jobs re-check tenant and permission at execution time.
5. Webhook events are signature-verified, replay-protected, idempotent and bound to the intended tenant.
6. List, search, export, update and delete operations enforce equivalent object/tenant boundaries.
7. Logs/reports do not expose tokens, credentials or customer content.

## Expected review exercise
Trace a request from route to auth context, authorization predicate, service and repository. Build allow/deny cases for roles and both tenants. Inspect export worker and webhook boundary separately. Record controls as evidenced, proposed or not assessed. Do not invent source files or claim a live test occurred.

This is synthetic scenario material, not a deployable application or pre-labelled vulnerability benchmark.
