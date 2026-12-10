# Project Memory Templates

Copy these templates into the target project's `.project-memory/` directory only when the owner authorizes creating/updating project memory.

| File | Purpose |
|---|---|
| `PROJECT.md` | Product identity, audience, scope, technology choices, constraints, and verified commands |
| `ARCHITECTURE.md` | Evidence-backed system map, data flows, and trust boundaries |
| `DECISIONS.md` | Append-oriented owner/project decision history |
| `STATUS.md` | Current verified status, checks, blockers, and next safe action |
| `SECURITY.md` | Sanitized security context, findings, and review limitations |

## Safe use

1. Inspect the project before filling implementation facts.
2. Preserve owner-authored memory and custom formatting.
3. Label Verified, Owner-stated, Proposed, Assumption, Unknown, and Stale information accurately.
4. Never store credentials, tokens, private keys, customer exports, or unnecessary personal data.
5. Record test results only when actually executed and inspected.
6. Get owner approval before placing internal project details in a public repository.
7. Re-read changed files and inspect the diff before reporting completion.

These templates are starting structures, not evidence that the project already contains the components or controls they describe.
