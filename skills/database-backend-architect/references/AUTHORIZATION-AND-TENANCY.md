# Authorization and Tenant Isolation

## Purpose
Authorize an actor against a specific resource and action in its current context. Authentication identifies the caller; authorization decides what that identity may do.

## 1. Model the decision
Use: Actor + Trusted Identity + Tenant/Organization + Resource + Action + Relationship/State + Relevant Attributes. "Logged in" and "role=admin" are not complete policies.

## 2. Inventory all access paths
Review API reads/writes, nested IDs, bulk actions, exports/search, webhooks, service callers, scheduled jobs, queue consumers, retries, admin/support tools, impersonation, break-glass, and maintenance scripts. Record identity source, tenant resolution, policy enforcement point, resource lookup, and denial behavior.

## 3. Trusted tenant context
Resolve tenant from validated membership, scoped credential, or verified service identity—not arbitrary client input. Pass tenant context explicitly through services and repository methods. Bind ownership into update/delete queries. A globally unique random ID is not an authorization control. Check nested child ownership through the parent boundary.

## 4. Row-level security
When RLS exists inspect table and command coverage; USING versus WITH CHECK; actual runtime role and bypass privileges; connection-pool context set/reset; views, triggers and privileged functions; migration-owner/runtime-role differences; and tests for missing/spoofed context and cross-tenant access. RLS is defense in depth; it does not prove every route or worker is protected.

For PostgreSQL pooled APIs, the safer default is transaction-local tenant context: after validating membership server-side, set it with `SET LOCAL` or parameterized `set_config('app.workspace_id', $1, true)` inside an explicit transaction, then run all scoped statements in that transaction. Commit/rollback clears the setting. `SET LOCAL` can disappear after a single autocommit statement, so verify transaction boundaries and pool mode. Do not rely on session-level `SET` per request unless a guaranteed reset runs on every success, exception, cancellation, and pool-return path. Test connection reuse by checking that tenant B cannot inherit tenant A's context. Never derive the trusted context from an unchecked client header or parameter.

## 5. Common failures
- Client-supplied tenant ID trusted without membership validation.
- Repository method omits tenant/resource predicate.
- Child resource fetched by ID without checking parent ownership.
- Worker trusts tenant identity embedded in an unchecked payload.
- Support/admin path bypasses policy without scope and audit.
- Pooled connection retains a previous request's tenant context.
- RLS protects reads but not writes or all relevant tables.
- Tests assert role labels, not real cross-tenant denial.

## 6. Synthetic test matrix
Test own-tenant allow, guessed foreign ID denial, missing/revoked membership, viewer write denial, spoofed tenant input rejection, cross-tenant nested resource denial, audited worker/admin authority, and RLS pool-context reset. Use synthetic identities/tenants only.

Prefer deny-by-default and stable errors that avoid resource enumeration. Log action/decision safely without tokens or unnecessary personal data. Record uninspected paths as Unknown, not Protected.
