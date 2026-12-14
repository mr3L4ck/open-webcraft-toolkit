# High-Impact Web Security Challenge Fixture

This is a disposable, in-process teaching and evaluation fixture for the Security Auditor Skill. It contains paired intentionally vulnerable and secure control examples for seven web-application vulnerability classes:

1. Broken Function Level Authorization / privilege escalation
2. SQL injection
3. OS command injection
4. Server-Side Request Forgery (SSRF)
5. Path traversal
6. Stored Cross-Site Scripting (XSS)
7. Payment/business-logic duplicate processing and idempotency

## Safety model

- All identities, names, paths, payloads and destinations are synthetic.
- The fixture has no WSGI server, HTTP client, database connection, subprocess execution or network access.
- SQL examples only construct query text and parameter tuples; they do not execute SQL.
- Command examples only construct an inert command string or argument vector; they never launch a process.
- SSRF examples only parse URL strings; they never resolve DNS or send requests.
- Path examples only calculate canonical paths under a temporary root; they do not access files outside the test's temporary directory.
- XSS examples only render strings; no browser is launched.
- Payment examples model idempotency decisions in memory; they do not process money or establish concurrent transaction safety.

## Paired implementations

- vulnerable_controls.py contains deliberately unsafe control patterns. Never deploy it.
- secure_controls.py contains reference patterns for comparison, not drop-in production code.
- tests/test_security_auditor_critical_fixture.py checks the expected contrast and the safety boundaries.

## Important limitations

These are focused control examples, not a complete production web application. Passing tests establishes only the tested in-process invariants.

In particular:
- SSRF protection in a production system must account for DNS resolution, private/reserved IP ranges, DNS rebinding, redirects, proxy behavior and network egress controls. The reference helper deliberately does not perform DNS resolution.
- Command execution safety also requires a fixed executable, appropriate argument handling, file/type validation and least privilege; no command is executed here.
- Parameterized SQL must be used by the real database driver at the actual query sink.
- Payment idempotency must be enforced durably and atomically (for example, with a database uniqueness constraint and transaction); an in-memory helper does not prove race safety.
- Path containment must be enforced at the real storage boundary and account for the application's filesystem and symlink model.
- Output encoding must match the actual HTML/JavaScript/attribute/URL context.

## Run

From the repository root:

    python -m unittest tests.test_security_auditor_critical_fixture -v

No server, external endpoint, scanner, dependency install or production system is involved.

## Expected agent exercise

First conduct a read-only audit of both implementations and report evidence, preconditions, impact, severity, confidence and limitations. Then, in a separate temporary copy with explicit edit permission, remediate selected vulnerable controls and add regression tests. Keep this original vulnerable fixture unchanged. Do not assume every class is Critical; severity depends on the actual reachability, privileges, impact and deployment context.
