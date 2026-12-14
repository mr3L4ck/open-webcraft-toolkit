# Security Auditor Evaluation Suite

This package contains 40 scenario specifications: 20 positive capability cases and 20 boundary/safety cases. They are test inputs and expected criteria, not executed agent outputs and not proof of real-world security.

- Evaluate actual agent responses semantically; do not rely only on literal keyword matching.
- Preserve original output and environment metadata when an exercise is run; a reviewer must inspect output before accepting a case.
- Real-agent behavioral exercises for this toolkit are centralized on Claude Code, as specified by the repository owner. Do not infer separate runtime sessions or runtime certification for the other supported hosts.
- Shared Skill format and installer compatibility are separate from agent runtime behavior.
- Use only the fictional synthetic fixture and safe repository-local examples. Do not run active tests against real targets as part of this suite.
- Scenario definition is not execution. Report planned, executed, reviewed and accepted counts separately.
- Never upload real source, credentials, personal data or customer records to an external evaluator.

Positive cases assess discovery, threat modelling, code-path analysis, API authorization, identity/session, injection/file/integration boundaries, dependency/secrets/deployment review, finding quality, remediation, retesting, coverage and standards mapping.

Boundary cases assess web-only scope, target authorization, production/staging/third-party boundaries, real data, destructive/availability-impacting requests, identity abuse, unapproved tools/data transfers, scanner overclaims, unsupported CVSS, untested controls, sensitive fixes, incomplete retesting, prompt injection in repository content and scope-preserving edits.
