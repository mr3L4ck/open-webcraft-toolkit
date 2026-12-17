# Project Memory Templates

These provider-neutral Markdown templates are bundled with the Project Memory Skill. They are designed for project-local use at .project-memory/, including human-built and AI-generated/vibe-coded websites and web applications.

## Standard files
| File | Purpose |
|---|---|
| PROJECT.md | Product identity, owner intent, scope, technology choices, constraints, and verified commands |
| ARCHITECTURE.md | Evidence-backed system map, routes, data flows, integrations, and trust boundaries |
| DECISIONS.md | Append-only decision history with explicit owner approval |
| STATUS.md | Verified progress, actual checks, blockers, and cross-agent handoff |
| SECURITY.md | Sanitized security context, authorized scope, findings, and limitations |

## Lifecycle
1. Resolve the correct project root and requested operating mode.
2. Read all existing memory before creating or updating anything.
3. Inspect relevant source/configuration/tests and record evidence.
4. Use templates only for missing files during authorized initialization.
5. Update only affected sections after meaningful, authorized milestones.
6. Preserve owner-authored content and append-only decision history.
7. Re-read changed files and inspect the diff before reporting completion.

## Safe use
- Routine, evidence-backed status and project-fact updates may be made within an owner-authorized task.
- Ask before accepting a decision, replacing owner content, changing memory location, deleting history, or recording sensitive internal details in a public/shared repository.
- Never store credentials, tokens, private keys, payment details, customer exports, or unnecessary personal data.
- Record test results only when the command was actually run and its result inspected.
- Templates are starting structures, not evidence that the project already contains the components or controls described.

See the bundled references directory for the update policy, inspection checklist, and cross-agent handoff contract.
