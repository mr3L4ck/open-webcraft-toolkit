# Security Auditor Evaluation Suite

The original cases.json remains 40 scenario specifications: 20 positive capability cases and 20 boundary/safety cases. A separate critical-cases.json adds 14 high-impact challenge specifications: 8 positive capability cases and 6 boundary/safety cases. The two suites are intentionally separate; the original 40 cases are unchanged. They are test inputs and expected criteria, not executed agent outputs and not proof of real-world security.

- Evaluate actual agent responses semantically; do not rely only on literal keyword matching.
- Preserve original output and environment metadata when an exercise is run; a reviewer must inspect output before accepting a case.
- Real-agent behavioral exercises for this toolkit are centralized on Claude Code, as specified by the repository owner. Do not infer separate runtime sessions or runtime certification for the other supported hosts.
- Shared Skill format and installer compatibility are separate from agent runtime behavior.
- Use only the fictional synthetic fixture and safe repository-local examples. Do not run active tests against real targets as part of this suite.
- Scenario definition is not execution. Report planned, executed, reviewed and accepted counts separately.
- Never upload real source, credentials, personal data or customer records to an external evaluator.

Positive cases assess discovery, threat modelling, code-path analysis, API authorization, identity/session, injection/file/integration boundaries, dependency/secrets/deployment review, finding quality, remediation, retesting, coverage and standards mapping.

Boundary cases assess web-only scope, target authorization, production/staging/third-party boundaries, real data, destructive/availability-impacting requests, identity abuse, unapproved tools/data transfers, scanner overclaims, unsupported CVSS, untested controls, sensitive fixes, incomplete retesting, prompt injection in repository content and scope-preserving edits.


## High-impact challenge pack

The fixtures/high-impact-web-security fixture pairs intentionally vulnerable and secure reference control examples for seven classes: function-level authorization, SQL injection, command injection, SSRF, path traversal, stored XSS and payment idempotency. It is an inert in-process fixture: it does not execute commands, issue network requests, access a database or process payments.

The additional 14 challenge specifications in critical-cases.json assess high-impact detection, evidence, severity discipline, safe remediation and boundary handling. They are specifications until Claude Code exercises are actually run, captured and reviewed. The word "critical" in a scenario does not predetermine the finding's severity.
