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
