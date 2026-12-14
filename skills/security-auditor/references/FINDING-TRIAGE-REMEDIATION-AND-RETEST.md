# Finding Triage, Remediation and Retesting

## Classification
- **Confirmed vulnerability:** direct source-path evidence or authorized safe reproduction establishes a security invariant failure.
- **Potential risk / unverified:** plausible weakness but meaningful path, reachability or precondition is unverified.
- **Defense-in-depth recommendation:** improvement without asserting an exploit.
- **Not assessed / blocked:** outside scope, unauthorized, unavailable or not inspected.

## Severity and confidence

Use Critical/High/Medium/Low/Informational with rationale covering impact, attacker capability/privilege, exposure, preconditions, affected users/tenants and mitigations. Confidence is independent: High (complete path/reproduction and key preconditions), Moderate (strong evidence with runtime assumption), Low (partial evidence). A high-severity hypothesis with low confidence remains potential, not confirmed. Do not derive severity from scanner labels or OWASP category. CVSS 4.0 is optional; include vector/score only when every component is supported. Never fabricate numeric scores.

## Finding record

Stable ID/title; classification/status; severity/rationale; confidence/rationale; affected file/line/symbol/route/method; revision/environment; attacker capability/preconditions; observed or code-supported behavior; redacted evidence; realistic impact/data; OWASP/CWE mapping; minimal remediation and approval dependency; regression test; retest status/revision.

## Remediation

Confirm edit permission and protected contracts; inspect diff and preserve owner modifications; reproduce with focused local test where possible; implement smallest fix enforcing invariant at server/data boundary; add positive/negative regression cases including role/tenant permutations; run safe checks and record exact command/revision/environment/result; review diff, secrets/logging, dependencies and compatibility; obtain specific approval for auth/authz/crypto/DB policy/migration/secrets/production-config changes; retest same preconditions and adjacent surfaces.

A proposal is not a fix; a patch without regression coverage is incomplete. Local pass does not prove staging/production fixed. Closure states: Fixed and retested, Partially fixed, Open, Accepted risk (named owner/review date), Blocked, Not retested. Report “no finding identified in reviewed scope,” never “secure” or “hack-proof.”
