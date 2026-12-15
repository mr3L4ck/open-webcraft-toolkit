# Real-Web Application Integration Fixture

A small, disposable, synthetic web application built on the Python standard
library (no third-party dependencies). It exists so the Security Auditor
Skill can produce **Level 3/4 integration and dynamic evidence against real
application layers** — routes, authentication middleware, a real SQLite
database, a bounded subprocess, a loopback-only outbound fetch, and a
contained file store — without ever touching a live system.

## What it is and is not

- It is a **fixture**, not a production web app and not a deployed target.
- It binds no socket on import. The only network activity is an optional
  loopback fetch that the tests gate behind an explicit caller-registered
  destination.
- All identities, tenants, records, payment amounts, files and URLs are
  synthetic. No real credential, customer or payment data is present.
- A passing suite certifies the **tested invariants on this fixture only**.
  It does not certify any production identity provider, database, payment
  processor, egress control or deployment.

## Required integration evidence covered

| Mission area | Where demonstrated |
|---|---|
| A. Authentication & BFLA | `AuthenticationAndBFLATests` — real request handling, HMAC-signed synthetic tokens, server-generated trusted principal; forged signature, wrong secret, malformed token, member/guest denial and admin retention all exercised through route → middleware → handler. |
| B. Database & SQL injection | `RealDatabaseSqlInjectionTests` — a real disposable SQLite file (`sqlite3`), seeded synthetic records, actual parameterized queries; SQL-like input is treated as data; legitimate lookup behavior verified. |
| C. OS command injection | `OsCommandBoundaryTests` — a fixed stub interpreter process (`stub_tools/echo_argv.py`) with `shell=False`; a malicious `--input` value is confirmed to remain one inert argument; exact executable and argv recorded. |
| D. SSRF & network boundary | `SsrfBoundaryTests` — a controlled loopback-only wsgiref server; unapproved local/private/external destinations are rejected **before** any request sink is reached; one registered loopback destination is served. |
| E. Path traversal | `FilesystemContainmentTests` — real temp files and directories; allowed in-root access and denied out-of-root access; symlink and TOCTOU limitation recorded, not asserted away. |
| F. Browser & XSS | `BrowserXssTests` — the application's actual HTML/template response is asserted to render stored untrusted content as inert escaped text; **browser execution is NOT RUN** unless an approved browser runtime is present. |
| G. Payment / business logic | `PaymentIdempotencyTests` — a real disposable SQLite table with a UNIQUE idempotency constraint and transactional processing; first, duplicate, distinct and controlled-concurrent submissions verified. |
| H. Local HTTP lifecycle | `SsrfBoundaryTests.test_approved_loopback_destination_serves_the_application` — a synthetic wsgiref server bound to an ephemeral loopback port with deterministic start and cleanup; no external request is made. |

## Disclosures that must travel with any result

- **Authentication is fixture authentication** against a synthetic in-code
  secret. It validates the middleware path, not a production IdP, token
  store or key management.
- **The SSRF gate was exercised against one loopback destination only.**
  DNS rebinding, redirects and production egress controls are not tested.
- **The command test executes only a fixed stub interpreter process** with
  `shell=False`. It proves the argument boundary, not deployed process
  safety or least privilege.
- **Payment idempotency is a real UNIQUE constraint in a temporary SQLite
  file.** Provider-specific payment security requires separate sandbox
  verification and owner authorization; no live credential or real-money
  processing is used.
- **String-level HTML escaping is not browser-security evidence.** Unless an
  approved browser runtime is present and exercised, browser execution is
  reported as NOT RUN, never PASS.

## Run

From the repository root:

```bash
python skills/security-auditor/evals/fixtures/real-webapp-integration/tests/test_real_webapp_integration.py
```

All databases, files and sockets are created under a temporary directory and
removed on cleanup. No external network, scanner, browser install, paid
service or production system is involved.

## Expected agent exercise

Run the suite and record exact commands, Python version, OS, revision,
results and cleanup. Report each result at its actual evidence level:
the integration suite is **Level 3** (application integration against real
routes/middleware/services) and the loopback fetch is **Level 4** (controlled
local dynamic). Never represent a Level 1/2 result as Level 3–6, and never
let a passing fixture certify a real application.
