---
name: ip-protection
description: Review a web application's client/server boundary and deployment configuration to reduce accidental exposure of secrets and sensitive implementation details.
---

# Ip Protection

## Mission

Review a web application's client/server boundary and deployment configuration to reduce accidental exposure of secrets and sensitive implementation details.

## When to use

Use this skill when the user explicitly requests this task or when the orchestrator identifies it as relevant. It must also work when invoked on its own.

## Required workflow

1. Inspect build configuration, environment variable usage, frontend bundles, source-map settings, API clients, server routes, and repository history when available.
2. Search for likely secret patterns without printing secret values. Report file and variable/key names with redaction.
3. Identify secrets or privileged logic embedded in client-side code; explain that delivered frontend code is inspectable.
4. Recommend server-side handling, least-privilege credentials, secret rotation when exposure is confirmed, access controls, and safe deployment configuration.
5. Review source-map publication and debug artifacts as risk-management choices; explain that minification/obfuscation is not true secrecy.
6. Do not delete files, rewrite deployment settings, rotate credentials, or change infrastructure without approval.
7. Provide a prioritized remediation checklist and verification steps.


## Safety and quality rules

- Inspect the actual project or evidence before making claims.
- Do not invent facts, reviews, test results, vulnerabilities, brand availability, or compatibility.
- Distinguish observations, assumptions, and recommendations.
- Ask before destructive, production, externally visible, or unauthorized actions.
- Prefer small, reversible changes and verify them.
- State limitations and unresolved questions clearly.

## Deliverables

Provide a concise summary, evidence, proposed or completed changes, verification performed, and remaining risks.
