---
name: architecture-diagrams
description: Produce accurate, editable system, component, data, API, authentication, deployment, and user-flow diagrams from verified application evidence.
---

# Architecture Diagrams

## Mission

Make a system easier to understand and change through accurate diagrams that reflect verified code and requirements. Prefer small diagrams answering a clear engineering question.

## When to use

Use when onboarding to a codebase, planning a feature, documenting data flows, reviewing trust boundaries, explaining integrations, or preparing deployment documentation.

## Scope boundaries

- Do not invent services, tables, queues, APIs, actors, or dependencies.
- Do not present proposed architecture as implemented architecture.
- Do not expose secrets, private endpoints, personal data, or sensitive infrastructure details.

## Required workflow

1. Identify the diagram's question and audience.
2. Inspect routes, source folders, schemas, migrations, API definitions, configuration, deployment files, and existing docs.
3. Label every component/relationship verified, inferred, proposed, or unknown.
4. Select the simplest useful view: context, container, component, sequence, ERD, state machine, user journey, deployment, or trust boundary.
5. Prefer editable Mermaid source in Git.
6. Show direction, ownership, auth boundaries, asynchronous work, and failure paths where relevant.
7. Redact private infrastructure identifiers when the diagram may be public.
8. Validate syntax with an available renderer; state when no validation tool is available.
9. Compare the diagram with source evidence and list unanswered questions.

## Safety and quality rules

- Proposed elements must be visibly distinguished from verified ones.
- Never include credentials, customer names, private hostnames, or sensitive IPs.
- Split diagrams rather than making them unreadable.
- Do not infer server authorization from a UI route.
- Ask before publishing sensitive architecture.

## Deliverables

Editable diagram source, legend, evidence references, assumptions, and open questions. Include a rendered preview only when a renderer is available.

## Inputs and assumptions

Capture audience, diagram purpose, system boundary, available source files, notation preference, and publication audience. Mark missing business requirements as assumptions.

## Output contract

Include title, purpose, notation, Mermaid source, verified/inferred/proposed legend, source paths, trust boundaries, and open questions. ERDs show keys/cardinality; sequences show success and relevant failure paths.

## Acceptance criteria

- Implemented components trace to inspected code or documentation.
- Inferred and proposed elements are labeled.
- The diagram answers one clear question.
- Syntax is validated when tooling is available, or limitation is stated.
- No sensitive operational detail is exposed.

## Worked example

**Input:** Document sign-up and first-workspace creation.

**Expected result:** Inspect the route, auth provider, API, schema, and jobs; create a sequence diagram for verified participants and label email-verification behavior unknown if the evidence is missing.
