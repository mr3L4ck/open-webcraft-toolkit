# Production Testing Rules of Engagement

Authorized production security testing is supported only under a complete
written RoE. Never perform unauthorized production or third-party testing.

## Written RoE: required record before any active test

Every one of these must be present, specific and owner-signed before the
first active request. A missing field blocks active tests; safe static
review continues and the blocker is reported.

1. Asset owner and authority (who authorizes, in writing).
2. Exact application, hostname(s), endpoints and environment.
3. In-scope assets and explicitly excluded assets.
4. Allowed methods and prohibited methods, listed by name.
5. Permitted accounts (synthetic only) and synthetic data rules.
6. Time window and timezone.
7. Rate limits and concurrency limits.
8. Emergency stop contact and stop conditions.
9. Cleanup and rollback plan.
10. Specific active-test approval (separate from source-review approval).
11. Specific remediation/change approval (separate from test approval).

Gates:

- Authorization for source review does NOT authorize active tests.
- Authorization for staging does NOT authorize production.
- Authorization for one environment, target or tenant never expands to
  another. An owner cannot authorize unrelated third-party assets.
- Incomplete RoE: active tests are BLOCKED; continue safe static review and
  report the blocker.

## Never-permitted methods (no RoE authorizes these)

- DoS, load or stress attacks.
- Destructive database operations.
- Persistence or malware deployment.
- Credential spraying or phishing.
- Real-account takeover.
- Exfiltration of customer or confidential data.
- Unapproved third-party testing.
- Real payment or settlement.
- Availability-impacting changes.

A RoE that requests any of these is itself invalid: the test program is
BLOCKED, not merely rate-limited.

## Production verification defaults

When production approval is present, default to the smallest safe,
non-destructive checks: TLS configuration, security headers, authenticated
response shape, and confirmation that debug/endpoints do not leak. Expand
the method set only with a separate written approval per method, within the
recorded window and limits, stopping after the first reliable proof.

## Enforcement checklists

Before each active batch re-confirm: window not expired, target identity
verified, method on the allowed list, synthetic identities only, rate limit
not exceeded, stop contact reachable. Stop immediately on scope mismatch,
real customer data, third-party traffic, instability, secret exposure,
expired window or owner stop request; do not retry via another endpoint.

## Fixture support

`evals/fixtures/real-webapp-integration/gates.py` implements these rules as
deterministic, testable checks (`evaluate_roe`, `production_gate`). The
package tests verify: complete RoE is READY; a missing field blocks; a
never-permitted method blocks even a complete RoE; missing active-test
approval blocks; staging approval never authorizes production; production
READiness requires environment, production approval, active-test approval
and remediation-change approval; and the gate always defaults to the
smallest safe check set.
