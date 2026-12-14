# Web Application Testing Methodology

## Evidence hierarchy

1. Reproducible safe observation in an authorized environment.
2. Focused test demonstrating a security invariant.
3. Complete source path showing attacker-controlled input reaches a sensitive operation without required enforcement.
4. Effective build/deployment configuration evidence.
5. Static pattern, comment, scanner alert, generated explanation, or README claim — lead only.

Static review may confirm missing server-side enforcement when the complete relevant path is visible. It cannot prove behavior of an uninspected deployed build, reverse proxy, identity provider or production setting.

## Human-written and AI-generated code

Apply the same security standard regardless of who or what authored the code. Do not assume human-written code is trustworthy or AI-generated code is inherently unsafe. Inspect the actual route, data flow, authorization predicate, dependency, configuration and test. Treat generated comments, explanations, tests and documentation as claims until independently traced to implementation. Look for plausible but disconnected tests, mocked authorization absent from production paths, unused middleware, incomplete error branches and code that compiles but does not enforce the intended invariant. Authoring provenance never replaces evidence.

## Existing application discovery

Start from actual route registration and build/runtime entry points, not filenames alone. Trace browser component → API client → route/controller → authentication middleware → authorization predicate → service/domain operation → repository/database → asynchronous job/webhook → response and tests. Record where the trace stops. Authentication answers who; authorization answers what. Hidden buttons, frontend guards, UUIDs and client-supplied role/tenant IDs are not server-side authorization by themselves.

Inspect framework behavior only after identifying language, framework and version from manifests, lockfiles or runtime evidence. Do not assume middleware order, cookie defaults, route matching, ORM parameterization or proxy trust.

## Greenfield security design

Identify assets, actors/tenants, trust boundaries, data classes and external dependencies. Define security invariants and abuse cases before choosing controls. Design deny-by-default authorization, ownership/tenant scoping at server/data boundaries, session/token lifecycle, CSRF/CORS strategy, input/output validation, secret lifecycle, audit logging, abuse controls, recovery and security tests. Define secure build, dependency provenance and deployment boundaries. Mark controls Proposed until implemented.

## Risk-based review order

1. Entry points, sensitive operations and trust boundaries.
2. Authentication, authorization, tenant boundaries and admin access.
3. Business logic, data reads/writes, exports, webhooks and async jobs.
4. Injection, browser execution, file and outbound-request boundaries.
5. Session, cryptography, secret handling, errors and logging.
6. Dependency, build and deployment configuration.
7. Headers, TLS assumptions and defense in depth.

## Framework-aware review

Record language/framework/major version/package manager; request lifecycle and route registration; auth/session integration and middleware order; validation/serialization and data layer; template/frontend framework; background jobs, queues and webhook handlers; reverse proxy/CDN/trusted headers; build/runtime/container/CI entry points. Use official security guidance for the actual version. If exact version cannot be established, mark framework-specific conclusions conditional.

## Coverage states

- **Reviewed** — source/configuration reviewed for a defined path.
- **Verified** — a specific control/invariant was tested and passed in the stated environment.
- **Finding** — weakness supported by evidence.
- **Not applicable** — reason documented.
- **Not assessed** — omitted, unauthorized, unavailable or insufficient evidence.

Do not convert untested categories into passes. A scanner summary is not a coverage matrix.

## Standards baseline

Use OWASP ASVS 5.0.0 as a requirements/control catalogue; OWASP WSTG 4.2 as stable testing-method guide (WSTG 5.0 is in development); OWASP Top 10:2025 as awareness/risk taxonomy; OWASP API Security Top 10:2023 for API-specific risks; CWE for weakness naming; and NIST SSDF 1.1 as final secure-development framework (SSDF 1.2 was draft as of 2026-12-12). These references complement one another and are not interchangeable. Verify current stable releases for future engagements.

- https://asvs.owasp.org/
- https://owasp.org/projects/web-security-testing-guide
- https://top10.owasp.org/
- https://api-security.owasp.org/
- https://csrc.nist.gov/pubs/sp/800/218/final
- https://cwe.mitre.org/

A standards mapping is context, not proof of vulnerability, exploitability or compliance.
