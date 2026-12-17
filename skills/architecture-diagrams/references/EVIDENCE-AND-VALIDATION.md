# Architecture Evidence, Privacy, and Validation

## 1. Evidence model

A diagram is trustworthy only when meaningful nodes and edges can be traced to inspected implementation or explicit requirements.

| Label | Use when | Example |
|---|---|---|
| Verified | Directly supported by code, executable config, schema, migration, test, or authoritative project artifact | API handler imports and calls a service |
| Observed | Seen in authorized local/runtime execution | A local request reaches a particular handler |
| Owner-stated | Explicitly supplied by product owner/user | "The first release supports team workspaces" |
| Inferred | Reasoned from multiple facts but not directly demonstrated | A page appears to call an API through a route loader |
| Proposed | Recommended and not yet implemented | A separate worker for a future report job |
| Unknown | Evidence is unavailable or insufficient | Live production database topology |
| Stale / Contradicted | Older documentation conflicts with current evidence | A diagram shows Express but current server bootstrap is Fastify |

Do not use a numeric confidence score unless a repeatable calibrated scoring method is defined. Describe the limitation instead.

## 2. Traceability unit

Track important relationships as well as components. A verified component connected by an unverified edge does not make the edge verified.

Recommended evidence register columns:

| Field | Meaning |
|---|---|
| Element ID | Stable node or edge identifier (for example N-API-01 or E-API-DB-01) |
| Diagram ID | Diagram containing the element |
| Claim | One precise statement about the node/edge |
| Status | Evidence label from the model |
| Source / requirement | Repository-relative path and line range, or user requirement reference |
| Inspection method | Static source, config, schema, test, observed execution, owner brief |
| Limitation | What this evidence does not prove |
| Checked at | Date/revision when evidence was inspected |

For Mermaid diagrams, use stable, simple node IDs and cite the evidence register in adjacent Markdown. Avoid long paths inside diagram nodes.

## 3. Evidence hierarchy and caution

For implemented behavior, prefer:
1. Direct source and executable configuration.
2. Database schema/migrations and API contracts.
3. Tests and fixtures (they prove behavior only within their test scope).
4. Build/CI/deployment configuration (proves configuration, not live deployment).
5. Runtime observation where authorized.
6. README, diagrams, comments, tickets and verbal summaries as claims to verify.

This is not a universal ranking for every question: an explicit owner requirement is authoritative for intended future behavior, while source is authoritative for what appears implemented. Keep these categories separate.

Never claim:
- A package dependency is used simply because it is installed.
- A login library protects every route.
- A UI route guard enforces server authorization.
- A schema file is the currently deployed schema.
- A CI workflow or Dockerfile proves successful production deployment.
- A webhook is signature-verified or idempotent without code/test evidence.
- A queue exists at runtime because a dependency appears in a manifest.

## 4. Validation levels

Report validation precisely:

- **Source review:** reviewed Mermaid text and checked basic structure.
- **Parser validation:** a compatible parser accepted the source.
- **Renderer validation:** a named renderer and version generated output.
- **Visual review:** a human/agent inspected rendered output for readability and correctness.
- **Architecture review:** nodes/edges were compared against evidence and requirements.

One level does not imply the next. A renderer can accept a diagram that is architecturally false; a correct source model can be visually unreadable.

When possible, validate with an already installed local tool and record exact command and version. Do not install dependencies or use a hosted renderer without approval. Never upload private source or sensitive diagrams to a remote service without explicit authorization.

### 4.1 Visual delivery and host capability

A Mermaid code block is editable source, not a rendered picture. Before promising a visual, determine what the active agent surface can actually display:

- If Mermaid is natively rendered in the conversation/IDE surface, use that preview and retain the source.
- Otherwise, use an already-installed and permitted local renderer such as Mermaid CLI only when execution and file output are authorized. Prefer SVG for scalable diagrams; provide the actual generated artifact through a host-supported attachment/preview mechanism.
- A file silently written to disk is not the same as a diagram shown to the user. State where the artifact was saved and how it is exposed.
- If no approved visual path exists, return editable source and a concise textual view summary, explicitly stating **source only — not renderer-validated**.
- Never claim that a diagram is visible, rendered, or visually reviewed merely because Mermaid code was generated or accepted by a parser.

If no renderer/parser is available:
- Review syntax conservatively against documented Mermaid patterns.
- Keep source simple and avoid experimental syntax.
- State "Source reviewed; not renderer-validated."
- Do not claim a rendered preview or visual QA.

## 5. Privacy and publication classification

Before durable diagrams, classify the audience:
- Private/internal engineering.
- Restricted security/operations.
- Public/open-source documentation.
- External vendor/customer hand-off.

Redact or omit secret values, access tokens, private keys, customer records, real tenant/account identifiers, private hostnames, internal IP ranges, sensitive resource IDs, and unnecessary operational attack-path detail. Use generic labels such as "Payment Provider", "Managed Database", or "Private Worker" when detail is unnecessary.

Architecture is often security-sensitive. Ask before publishing, sending to a third party, or including detailed trust/deployment maps in a public repository.

## 6. Final validation checklist

- [ ] Correct mode: As-Is, To-Be, Transition, Feature Impact, or Audit.
- [ ] System boundary and audience stated.
- [ ] Each high-impact node and edge has evidence or an explicit requirement.
- [ ] Unknown and inferred links are visibly identified.
- [ ] Proposed components are not described as implemented.
- [ ] Request/data direction and ownership are understandable.
- [ ] Authentication is distinct from authorization.
- [ ] Trust boundaries and sensitive data paths are safely redacted.
- [ ] Failure/retry paths are included for important external/async workflows.
- [ ] Diagram is legible and answers one question.
- [ ] Renderer/parser status accurately reported.
- [ ] No secrets or unnecessary private infrastructure details included.
- [ ] Open questions and next-step dependencies are recorded.
