# API Authorization and Multi-Tenant Security

## API inventory

Derive endpoints from router registration, framework conventions, gateway configuration and tests. Record method, route, handler, authentication requirement, authorization rule, objects, roles/tenants, side effects and evidence. Include REST, GraphQL, HTTP RPC, webhooks and internal web APIs belonging to the app. Do not assume undocumented or frontend-only APIs are private.

## Authorization dimensions

Review function (may this identity invoke the operation?), object (may it access this record?), property (may it read/change this field?), tenant (does it remain inside the authenticated workspace?), context (do ownership/state/approval/time/business rules hold?), and execution path (controller, service, export, queue, job, webhook and API versions).

Build a role/action/resource matrix with allowed and denied paths. Test both with synthetic identities.

## BOLA/IDOR and tenant isolation

Trace caller identity from trusted server-side authentication context. Enforce ownership and tenant scope at server/data boundary. Do not trust browser-supplied object IDs, tenant IDs, roles, account IDs or owner IDs without server-side relationship checks.

Inspect ID-only lookup/update/delete; unscoped list/search/export; child objects without parent ownership; jobs trusting tenant context from payload; cache/storage keys omitting tenant; webhook correlation without tenant binding; and authorization applied only in UI or one API version. UUIDs reduce guessing, not authorization.

## Function and property authorization

Compare roles to handler-level enforcement. Check mass assignment and serialization so callers cannot set privileged fields, tenant ownership, billing state, moderation flags or internal status. Validate response fields as well as writes. Authentication alone is insufficient.

## Safe verification

Only with complete RoE: provision two synthetic tenants and least-privileged test users; create non-sensitive objects; exercise allowed/denied paths; assert no cross-tenant side effects; stop after first reliable proof; clean up synthetic data and retain redacted evidence. Prefer focused tests. Active requests require separate authorization and strict limits.

Use OWASP API Security Top 10:2023 to prompt review of object/function/property authorization, resource consumption, sensitive business flows, SSRF, misconfiguration, inventory/version management and unsafe API consumption. Check applicability; do not allege every category.

For findings include route/method, identity/role, tenant/object, server-side enforcement path, missing predicate, safe evidence, realistic unauthorized action, affected data, regression assertion and related routes/jobs. Never read another real user's data to prove impact.
