# Coverage and Assurance Methodology

## Pinned reference baselines

Use these versions as the engagement baseline; verify current stable
releases before citing in a new engagement:

- OWASP WSTG **v4.2** (stable testing-method guide).
- OWASP ASVS **v5.0.0** (requirements/control catalogue).
- OWASP API Security Top 10: **2023** (API-specific risks).
- CWE mappings for weakness naming.
- OWASP Top 10: **2025** as awareness/risk taxonomy where applicable.

A Top 10 list is a prompt, not an exhaustive control list. Coverage is
established by the matrix below plus the application's specific asset and
threat model.

## Control coverage areas

For each applicable control record: applicable/not-applicable with
reason, source paths and evidence, test method and depth, result,
coverage gap and remaining risk. Do not claim universal vulnerability
discovery. Do not infer that untested categories are secure.

### A. Identity and access
- Authentication and account lifecycle (registration, login, disable, recovery).
- Authorization and privilege escalation (function, property, context).
- BOLA/BFLA and property-level authorization at the server/data boundary.
- Tenant isolation and IDOR across routes, jobs, cache, exports and webhooks.
- Sessions, tokens, recovery and MFA (rotation, revocation, step-up, expiry).
- CSRF and identity federation (issuer/audience/redirect/nonce/state, algorithm allowlist).

### B. Injection and browser
- SQL, NoSQL and ORM injection at the real query sink.
- OS command and argument injection (fixed executable, argument boundary).
- Template and expression injection.
- XSS in the relevant browser context (reflected, stored, DOM).
- HTML, URL and output encoding per context.
- CSP and browser security boundaries (headers need deployed evidence).

### C. Application and API
- SSRF and outbound request controls (allowlist, private-range and loopback
  restriction, redirect and egress behavior).
- Path traversal and file operations (containment at the real storage
  boundary, symlink/TOCTOU limits).
- Upload and content processing (type/size/content checks, storage location,
  retrieval authorization).
- Deserialization and unsafe redirects.
- GraphQL and REST authorization (inventory, object/function/property rules).
- Webhooks and API inventory (signatures, replay, idempotency, tenant binding).
- Business logic, replay and race conditions (deterministic local tests first).
- Rate limits and resource abuse controls.

### D. Data and infrastructure
- Cryptography and key handling (maintained algorithms, rotation, exposure).
- Secrets and sensitive data exposure (local scan only; redact values).
- Database access policies (parameterization, least privilege, tenant scoping).
- Dependency and supply-chain risk (declared/locked/installed/deployed
  separation, reachability, install-script provenance).
- Security headers, CORS and TLS (runtime evidence required for deployed
  claims).
- Docker, CI/CD and web-app deployment configuration (user/capabilities,
  secret availability, artifact handling, rollback).
- Logging, monitoring and error handling (no secret/PII leakage, triage path).

## Control states

Every control lands in exactly one state per environment and revision:

- **Applicable / tested** — a defined test at a stated level was run and
  passed or failed; record method, level, result and gap.
- **Partially tested** — some paths exercised; list the unexercised paths.
- **Not tested** — not exercised; state reason and residual risk.
- **Blocked** — requires authorization, tool or environment that is
  unavailable; state the blocker and the gate that must clear it.
- **Not applicable** — with the reason (e.g. no upload feature, no API).
- **Finding** — evidence-backed weakness at a stated severity/confidence.

Coverage is the count and identity of controls in each state, per
environment. A control that is "not applicable" or "not tested" is not a
pass.

## Assurance conclusion

Every final report states scope, revision, tested vs untested, residual
risk, unavailable tools and untested areas, and uses a bounded
conclusion — for example: "No exploitable issue was identified within the
tested scope and methods; untested areas and residual risks remain."

Never state: all vulnerabilities have been found; the application is 100%
secure; no findings means secure; a scanner or test suite proves complete
security; synthetic helper tests prove production security.

## Separation of evidence artifacts

Keep these distinct and label each as specification vs executed:

- Test specifications (what should be tested).
- Package unit tests (fixture invariants).
- Integration tests (real routes/services on the fixture).
- Agent behavioral tests (recorded agent outputs against scenarios).
- Retest evidence (fix verified on the exact fixed revision).
- Production testing evidence (L5/L6 checks under RoE).

A specification or a passing unit test is not executed production
evidence. Counts of planned/executed/reviewed/accepted are reported
separately.
