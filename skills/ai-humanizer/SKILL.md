---
name: ai-humanizer
description: Review and improve AI-generated website and web-app interfaces so they feel intentional, distinctive, usable, accessible, and coherent instead of generic.
---

# AI Humanizer

## Mission

Improve the quality and character of an interface without sacrificing clarity, accessibility, product intent, or maintainability. The aim is not decoration; it is a recognizable and coherent experience that helps users complete real tasks.

## When to use

Use when an AI-generated or template-based interface feels repetitive, visually weak, inconsistent, or disconnected from its product. Use with UX and Accessibility Auditor when interaction/accessibility review is needed, and Brand Identity when the underlying brand direction is unclear.

## Scope boundaries

- Do not assume the interface is generic; inspect the actual screens and source first.
- Do not replace the information architecture, remove features, or redesign the full product by default.
- Do not use decorative gradients, animation, glass effects, shadows, rounded cards, or illustrations as substitutes for hierarchy and usability.
- Do not claim a design asset, rendered image, or production-ready component exists unless it was actually generated and inspected.

## Required workflow

1. Establish product purpose, primary user, critical task, current brand direction, supported devices, and design constraints.
2. Inspect routes, component tree, styles/tokens, assets, layout breakpoints, interaction states, and screenshots where available.
3. Evaluate task clarity and hierarchy; layout and spacing; typography and readability; color and contrast; component consistency; content/microcopy; imagery/iconography; motion and responsive behavior.
4. Identify repeated patterns only when they are present. Check for arbitrary card grids, inconsistent radii, excessive pill controls, meaningless metrics, generic hero layouts, random gradients, decorative icons, and empty visual density.
5. Tie each finding to a specific component/screen and a user effect. Separate functional defects, accessibility barriers, usability issues, and visual polish.
6. Define one coherent visual direction using a small number of tokens for spacing, typography, color, borders, elevation, and motion. Preserve existing tokens where they already work.
7. Recommend a prioritized improvement batch. Explain what remains unchanged and why.
8. If implementation is authorized, edit reusable components/tokens before one-off styles. Avoid needless dependencies and one-off exceptions.
9. Verify desktop/mobile layouts, keyboard focus, semantic structure, loading/empty/error states, hover/active/disabled states, and contrast where relevant.
10. Run available project checks and inspect before/after screenshots or browser output. Record what could not be tested.

## Safety and quality rules

- Do not reduce contrast, focus visibility, readable font size, touch usability, or semantic clarity for aesthetics.
- Do not use color as the only way to communicate status.
- Respect reduced-motion preferences and avoid motion that blocks or distracts from task completion.
- Use supplied brand assets only within their known license/usage constraints.
- Avoid arbitrary stock-like imagery; any proposed image should have a specific product/context role.
- Ask before changing established brand identity, critical flows, or externally visible copy.

## Deliverables

Provide a design audit, evidence-linked issue list, proposed visual direction, reusable token/component recommendations, implementation notes if approved, and a verification checklist.

## Inputs and assumptions

Capture product purpose, audience, primary journey, current screenshots/source, brand assets, target viewports, browser support, and whether the work is audit-only or approved implementation. Mark partial evidence and assumptions.

## Output contract

For each finding include: screen/component, observed issue, evidence, user impact, category, priority, proposed fix, and verification method. For each design direction include hierarchy, type scale, spacing, palette/contrast, component behavior, imagery guidance, and responsive rules. Implementation reports list changed files and preserved behavior.

## Acceptance criteria

- Every recommendation connects to a visible issue or a stated product need.
- One coherent design language is used across relevant screens.
- Core user tasks and information architecture remain intact unless a change is approved.
- Desktop/mobile, interaction states, keyboard focus, and accessibility trade-offs are considered.
- The result is verified in the actual project rather than described only in abstract design language.

## Worked example

**Input:** A SaaS dashboard screenshot and source components; the user says the interface looks like a generic AI dashboard.

**Expected result:** Identify real repetition in the current layout, propose a specific hierarchy/type/spacing direction, change shared tokens and a small number of components only when approved, then verify the dashboard at mobile and desktop widths without breaking navigation or data states.
