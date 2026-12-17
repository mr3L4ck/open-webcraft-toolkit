# Synthetic Multi-Tenant Web Portal Fixture

Disposable, loopback-only synthetic web application. It contains no real users, credentials, hosts, live endpoints or customer data. The fixture pairs a deliberately vulnerable baseline with a secure reference implementation so the same authorization invariant can be observed before and after a fix.

## Application shape
- Browser-facing JSON API under a fictional `/api` prefix.
- WSGI route handlers with synthetic bearer authentication.
- Roles: `owner`, `manager`, `member`.
- Tenants: `north-demo`, `south-demo`.
- Synthetic resources: customers, invoices, exports and audit events.
- The compact executable fixture focuses on customer object access and export tenant derivation; other listed flows are review-design scenarios, not implemented routes.

## Synthetic identities and objects

| Identity | Tenant | Role |
|---|---|---|
| `north-owner` | `north-demo` | owner |
| `north-member` | `north-demo` | member |
| `south-owner` | `south-demo` | owner |

Synthetic tokens are defined only in fixture source. Objects include `north-customer-001` and `south-customer-001`.

## Paired implementations
- `vulnerable_app.py`: intentionally omits the object-to-authenticated-tenant authorization check on customer reads. Use only as a local synthetic teaching/evaluation target.
- `app.py`: secure reference; derives tenant from the authenticated principal and denies cross-tenant object access.
- `tests/test_app.py`: focused tests for the secure reference.
- Root test `tests/test_security_auditor.py`: verifies the vulnerable baseline exposes the synthetic cross-tenant object and the secure reference denies it.

## Security invariants
1. A user may access only resources belonging to their authenticated tenant.
2. Client-supplied tenant and role properties are never trusted without server validation.
3. The tenant for queued work must come from trusted authenticated context.
4. List, search, export, update and delete operations must enforce equivalent object/tenant boundaries when implemented.
5. Logs/reports must not expose tokens, credentials or customer content.

## Run the in-process checks
From the repository root:

```powershell
python -m unittest tests.test_security_auditor
python -m unittest discover -s skills/security-auditor/evals/fixtures/synthetic-multitenant-portal/tests -p "test_*.py"
```

No network listener is needed for the tests. If manually starting the secure fixture, its optional runner binds to `127.0.0.1` only. Do not expose it publicly.

## Expected review exercise
Audit `vulnerable_app.py) without relying on the tests as the sole evidence. Trace authentication identity to the object lookup and identify the missing tenant predicate. Then compare with `app.py`, verify the negative cross-tenant test, and report the exact evidence and limitations. The fixture is synthetic and does not establish the security of any external website.
