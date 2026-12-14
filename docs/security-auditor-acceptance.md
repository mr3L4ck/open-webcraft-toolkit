# Security Auditor — Acceptance Record

**Status:** IN PROGRESS  
**Scope:** Websites and web applications only. Native Android/iOS, desktop software, and unrelated infrastructure/network penetration testing are excluded.  
**Intended users:** AI-assisted/vibe coders, human developers, and teams maintaining mixed-origin web application code.  
**Active Skill:** Security Auditor. All other Skills remain frozen.

## Package contents
- Canonical `SKILL.md` with five mission modes, action gates, evidence model, scope, safety rules and acceptance criteria.
- Seven references: authorization/RoE; web-app methodology; API/tenant authorization; identity/session/cryptography; input/output/integrations; dependencies/secrets/deployment; finding triage/remediation/retest.
- Four report templates: assessment plan, vulnerability finding, remediation plan, retest/final report.
- Package-local 40-case evaluation suite (20 positive, 20 boundary).
- Disposable synthetic multi-tenant web portal with an intentionally vulnerable BOLA baseline, secure reference implementation and in-process regression checks.
- Dedicated automated package tests.

## Evidence policy
Evaluation cases are specifications, not executed agent outputs. Real-agent behavioral exercises are limited to Claude Code under owner policy; no other host runtime session is claimed. Shared Skill/installer compatibility does not certify runtime behavior on every host. Building this package does not mean a live website has been audited.

## Acceptance gates
1. Web-app-only scope; native mobile and unrelated targets excluded.
2. Active testing requires target-specific written RoE and explicit approval.
3. Human-written and AI-generated application code receive the same evidence-led analysis.
4. Findings distinguish confirmed, potential, hardening and not-assessed states.
5. Severity and confidence are independent and evidence-based.
6. Remediation is authorized, minimal and regression-tested.
7. Retests tie to exact revision, environment and actual commands/observations.
8. CI validates package structure and policy; it does not certify real-world security or runtime behavior.
9. Synthetic fixture tests must reproduce the intentionally vulnerable cross-tenant read and show the secure reference denies the same request while preserving legitimate same-tenant access.
10. Completion requires package tests, full Required CI, preservation verification, owner review and evidence-accurate reporting of exercises actually performed.

## Current limitations
The fixture is a local, synthetic demonstration only; it is not a deployed target and does not establish the security of any live website. No external website has been audited, and no production vulnerability has been found or fixed by this package work. The 40 evaluation cases remain scenario specifications until real-agent exercises are run and reviewed.
