---
name: ai-humanizer
description: Review and improve an AI-generated website or web-app interface so it feels intentional, distinctive, usable, accessible, and coherent rather than generic.
---

# Ai Humanizer

## Mission

Review and improve an AI-generated website or web-app interface so it feels intentional, distinctive, usable, accessible, and coherent rather than generic.

## When to use

Use this skill when the user explicitly requests this task or when the orchestrator identifies it as relevant. It must also work when invoked on its own.

## Required workflow

1. Inspect the app's pages, components, styles, assets, and responsive breakpoints. Identify the framework and existing design system.
2. Evaluate visual hierarchy, typography, spacing, density, color, layout repetition, copy tone, icon consistency, states, accessibility, and mobile behavior.
3. Identify generic patterns (for example, repetitive hero-card grids, arbitrary gradients, excessive rounded cards, meaningless metrics, generic copy) only when actually present.
4. Preserve product intent, information architecture, brand constraints, and working behavior. Do not redesign everything by default.
5. Produce a prioritized audit: issue, evidence/location, user impact, recommendation, effort.
6. If editing is authorized, implement a small coherent batch. Reuse tokens/components; avoid introducing unnecessary dependencies.
7. Check responsive states, keyboard focus, semantic structure, loading/empty/error states, and visual consistency.
8. Run available project checks and report exactly what was or was not verified.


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

- Identify the target journey, intended audience, primary device sizes, brand constraints, and whether the task is an audit, redesign proposal, or approved implementation.
- Use screenshots, routes, source files, or reproducible steps as evidence. If only partial evidence exists, label the review as partial.
- Preserve the product's actual purpose and existing working behavior unless a change is explicitly requested.

## Output contract

For each issue, report: screen or component, observed behavior, evidence, user impact, priority, recommendation, and verification method. Separate visual polish from usability, accessibility, and functional defects. For implementation work, list changed files and note preserved behavior.

## Acceptance criteria

- Recommendations address identifiable user problems rather than personal taste.
- Desktop, mobile, keyboard, responsive states, and loading/empty/error states are considered when relevant.
- No feature is removed, hidden, or materially changed without explaining the trade-off.
- Visual improvements do not reduce contrast, focus visibility, readability, or interaction clarity.

## Worked example

**Input:** A dashboard screenshot and a request to make it feel less generic.

**Expected result:** A prioritized audit of hierarchy, spacing, typography, component consistency, and meaningful brand cues; then a small set of specific design changes with affected components and a before/after verification checklist.
