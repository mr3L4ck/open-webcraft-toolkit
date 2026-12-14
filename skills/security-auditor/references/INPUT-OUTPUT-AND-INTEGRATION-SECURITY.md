# Input, Output, File and Integration Security

Trace untrusted route/query/body/header/cookie/upload/job/webhook/partner values to sensitive sinks. Review SQL/NoSQL/LDAP, shell/process, templates, HTML/attribute/URL/JS contexts, schema validation, normalization, deserialization, parsers, archive extraction and redirects. Validation does not replace parameterized APIs or contextual output encoding; client validation is not a server control.

Review reflected/stored/DOM XSS, unsafe HTML sinks, template escaping, CSP, CSRF for cookie-authenticated state changes, CORS origin/credential behavior, framing, mixed content and sensitive caching. CORS is not authentication or authorization. Runtime headers need authorized environment evidence.

For SSRF, trace user-controlled URLs into HTTP clients, previews, renderers, webhook testers, unfurlers and importers. Review scheme/host allowlists, DNS/IP validation, redirects, private/link-local restrictions, proxy, egress and response limits. Never probe metadata endpoints, internal networks, vendors or arbitrary hosts. Dynamic checks require exact approved test host/mock endpoint.

For uploads, review size/type/content checks, normalized filenames, storage outside executable web roots, generated names, archive traversal, access controls, download disposition, retrieval authorization and cleanup. Do not upload executable payloads or overwrite/delete files during testing.

For webhooks/integrations, verify signatures/timestamps, replay protection, event-to-tenant binding, idempotency, schema, secret storage and retries. Use provider-approved test mode only; do not trigger real payments, emails or provisioning.

Model business state transitions for checkout/refunds/invitations/approvals/quotas/inventory/exports. Review replay, duplicate requests, ownership gaps, inconsistent state and check-then-act races. Prefer deterministic local tests; no live concurrent/state-changing probes without separate approval.
