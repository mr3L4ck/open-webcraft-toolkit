---
name: ip-protection
description: Audit a web application's client/server boundary, repository exposure, and asset usage to reduce accidental disclosure of secrets and protect maintainable product IP.
---

# IP Protection Advisor

## Mission

Reduce accidental exposure of credentials, privileged logic, proprietary data, and third-party assets. Explain what can and cannot remain secret after code is delivered to a browser.

## When to use

Use when reviewing environment variables, client bundles, source maps, public repositories, API boundaries, third-party assets, or deployment configuration. Complements Security Auditor with a focus on exposure boundaries.

## Scope boundaries

- This is a technical review, not legal advice or a guarantee of copyright, patent, trademark, or trade-secret protection.
- Browser-delivered JavaScript, HTML, styles, prompts, and assets are inspectable; minification is not secrecy.
- Do not rotate credentials, delete artifacts, change repository visibility, or alter production settings without approval.

## Required workflow

1. Identify the authorized repository, application, environments, and review scope.
2. Map browser-delivered code and assets against server routes, APIs, database access, and privileged operations.
3. Inspect build-time variables, public runtime configuration, source maps, debug files, bundles, and deployment artifacts.
4. Search for likely secret patterns with safe local methods. Never print secret values; report paths and variable/key names with redacted evidence.
5. Distinguish public identifiers from secrets. A public client key may still require restrictive server-side authorization.
6. Review exposure of private business rules, privileged API credentials, signing keys, database credentials, and internal endpoints.
7. Review third-party libraries, fonts, icons, images, and copied code for provenance and license notices.
8. Recommend server-side enforcement, least-privilege credentials, scoped tokens, secret rotation after confirmed exposure, and access controls.
9. Re-check approved fixes without disclosing secrets.

## Safety and quality rules

- Never include secret values in terminal output, reports, screenshots, examples, or commits.
- Treat pattern matches as leads, not proof a credential is valid.
- Do not upload source code or secret-bearing files to third-party scanners without permission.
- Do not rotate keys, delete files, or modify infrastructure without approval.
- Recommend legal review for ownership and licensing uncertainties.

## Deliverables

Client/server exposure map, finding register, secret-handling recommendations, asset/license concerns, remediation priorities, and verification checklist.

## Inputs and assumptions

Identify repository, deployment target, build system, environment naming, public/private API boundaries, and whether repository history is in scope. Do not assume a gitignored .env file is safe.

## Output contract

Each finding includes ID, severity, confidence, affected path, redacted evidence, exposure type, impact, preconditions, remediation, owner/action, and retest status. Classify as confirmed exposure, potential exposure, or hardening recommendation.

## Acceptance criteria

- No secret value is disclosed.
- Confirmed issues have reproducible, redacted evidence.
- Browser-delivered code is treated as inspectable.
- Privileged decisions and credentials remain on an appropriate server-side boundary.
- Legal/provenance concerns are flagged without legal conclusions.

## Worked example

**Input:** A React app uses an environment variable for a third-party service key and publishes source maps.

**Expected result:** Determine whether the key is bundled into browser assets, redact evidence, verify the key type only from authoritative documentation, recommend rotation if exposure is confirmed, and retest without printing the key.
