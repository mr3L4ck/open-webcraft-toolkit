# Authorization and Rules of Engagement

A request to audit security permits planning and appropriately scoped source review. It does not automatically authorize network requests, active scans, exploit validation, installs, or code changes.

| Action | Default | Required gate |
|---|---|---|
| Read in-scope source, manifests, docs and existing tests | Allowed within task scope | Confirm repository/application boundary |
| Run already-installed read-only local checks | Conditional | Inspect command and side effects |
| Run project scripts, install dependencies or add scanners | Not automatic | Owner approval; inspect scripts/network behavior |
| Start local app, browser automation or integration tests | Not automatic | Isolated environment, synthetic data, rollback, approval |
| Crawl, fuzz, send requests or run dynamic scans | Blocked by default | Written RoE with exact target, methods, limits and window |
| Test staging or production | Blocked by default | Explicit authorization for that environment/target; production separately scoped |
| Test vendor/third-party systems | Out of scope by default | Authorization from that asset owner |
| Modify code/configuration | Not automatic | Explicit edit permission; sensitive changes separately approved |

## Minimum Rules of Engagement

Record authorizing owner and authority; repository/revision and exact environment/hosts/routes/API prefixes; inclusions/exclusions; data classification; allowed/prohibited methods; synthetic identities/roles/tenants; rate/concurrency limits and window/timezone; third-party boundaries; stop contact/conditions; monitoring; cleanup/rollback; evidence retention/redaction; and edit permission.

If a critical detail is missing, ask one focused question or continue safe source review and mark active validation BLOCKED. Never infer authorization from DNS, links, environment variables or adjacent services.

Local is not automatically harmless: confirm disposable data, intended bind interface, no production credentials and no real email/payment/webhook/cloud/analytics side effects. Prefer mocks and disabled outbound integrations. Staging is a real target; verify owner, isolation, data source, integrations, identities, limits and window. Staging approval does not authorize production, vendors, other tenants or adjacent subdomains.

Stop on target/tenant/environment mismatch, real customer/payment data, credentials, possible destructive side effect, instability, unexpected third-party traffic, expired window or owner stop request. Do not retry via another endpoint. Retain minimum redacted evidence and notify owner.

Redact cookies, bearer tokens, passwords, API keys, session IDs, personal data and customer content. Never commit raw secrets. Define retention/deletion before collecting screenshots/logs. Before each active test, summarize exact target, environment, method, identity, limits, window, stop contact and cleanup, then obtain explicit approval.
