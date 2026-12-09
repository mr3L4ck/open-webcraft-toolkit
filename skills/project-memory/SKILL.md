---
name: project-memory
description: Maintain portable, structured project context across sessions and AI agents using transparent files that can be reviewed and edited by the project owner.
---

# Project Memory

## Mission

Maintain portable, structured project context across sessions and AI agents using transparent files that can be reviewed and edited by the project owner.

## When to use

Use this skill when the user explicitly requests this task or when the orchestrator identifies it as relevant. It must also work when invoked on its own.

## Required workflow

1. Look for `.project-memory/` and read existing project files before asking the user to repeat context.
2. Verify project facts against current files; mark unverified or stale facts explicitly.
3. Maintain PROJECT.md, ARCHITECTURE.md, DECISIONS.md, STATUS.md, and SECURITY.md using the provided templates.
4. Record decisions with date, context, options, decision, and consequences. Do not silently rewrite historical decisions.
5. Keep STATUS.md concise and current: completed, in progress, blocked, next.
6. Never store credentials, access tokens, private keys, personal data, or unnecessary sensitive information.
7. Ask before creating or modifying memory files if write permission is unclear.
8. Summarize what changed so another agent can resume safely.


## Safety and quality rules

- Inspect the actual project or evidence before making claims.
- Do not invent facts, reviews, test results, vulnerabilities, brand availability, or compatibility.
- Distinguish observations, assumptions, and recommendations.
- Ask before destructive, production, externally visible, or unauthorized actions.
- Prefer small, reversible changes and verify them.
- State limitations and unresolved questions clearly.

## Deliverables

Provide a concise summary, evidence, proposed or completed changes, verification performed, and remaining risks.
