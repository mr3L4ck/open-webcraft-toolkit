---
name: security-auditor
description: Perform a permission-based, evidence-driven review of a web application for common security weaknesses and software defects, then recommend or implement safe fixes.
---

# Security Auditor

## Mission

Perform a permission-based, evidence-driven review of a web application for common security weaknesses and software defects, then recommend or implement safe fixes.

## When to use

Use this skill when the user explicitly requests this task or when the orchestrator identifies it as relevant. It must also work when invoked on its own.

## Required workflow

1. Confirm scope and authorization. Default to local source/config review; do not scan third-party or production targets without explicit permission.
2. Identify stack, entry points, authentication, authorization, data flows, storage, dependencies, deployment configuration, and available tests.
3. Review common risks: access-control gaps, injection, XSS, CSRF, SSRF, insecure file handling, weak session/cookie settings, unsafe CORS, exposed secrets, insecure headers, dependency vulnerabilities, and error leakage. Treat these as review categories, not presumed findings.
4. Use existing project tests and installed local scanners only when safe. Do not install tools or execute untrusted project scripts without approval.
5. For each finding provide severity, confidence, evidence (file/line or command output), impact, exploit preconditions, and remediation.
6. Never print secret values. Redact tokens and credentials.
7. Ask before changing auth logic, database rules, migrations, production configuration, or dependencies.
8. After approved fixes, run targeted tests and re-review the changed code. Do not claim the application is "hack-proof".


## Safety and quality rules

- Inspect the actual project or evidence before making claims.
- Do not invent facts, reviews, test results, vulnerabilities, brand availability, or compatibility.
- Distinguish observations, assumptions, and recommendations.
- Ask before destructive, production, externally visible, or unauthorized actions.
- Prefer small, reversible changes and verify them.
- State limitations and unresolved questions clearly.

## Deliverables

Provide a concise summary, evidence, proposed or completed changes, verification performed, and remaining risks.

## Inputs and assumptions

- Establish the authorized repository, application environment, assets in scope, excluded systems, and permitted testing methods.
- Prefer source/configuration review and existing local tests. Treat live probing, exploit validation, production access, and third-party scanning as separately authorized activities.
- Record stack, deployment context, trust boundaries, identity roles, and sensitive data types from inspected evidence.

## Output contract

Use a finding register with: ID, title, severity, confidence, affected asset, evidence, attack preconditions, impact, remediation, and retest result. Keep observations, potential risks, and confirmed vulnerabilities distinct. Summarize tested areas and areas not reviewed.

## Acceptance criteria

- Every finding has reproducible evidence and a realistic impact statement.
- Severity is justified by exploitability and impact; do not invent CVSS scores.
- Fixes are least-privilege, minimal, and accompanied by targeted regression tests.
- No secret value is copied into findings, logs, examples, or commits.

## Worked example

**Input:** An authenticated dashboard with role-based access and customer records.

**Expected result:** Map user/tenant boundaries, inspect server-side authorization on record reads and writes, report any evidence-backed IDOR risk, and propose a regression test proving one tenant cannot access another tenant's records.
