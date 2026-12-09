---
name: ux-accessibility-auditor
description: Audit website and web-app journeys for usability, responsive behavior, interaction clarity, and WCAG-aligned accessibility issues.
---

# UX and Accessibility Auditor

## Mission

Find barriers that prevent people from understanding, navigating, and completing important tasks through evidence-based usability and accessibility review.

## When to use

Use when reviewing interfaces, forms, navigation, responsive states, or preparing a release. Use AI Humanizer for visual distinctiveness; use this skill for usability and accessibility behavior.

## Scope boundaries

- Do not claim WCAG conformance from an automated scan or screenshot alone.
- Do not generalize every disability experience from one test method.
- Do not remove or materially alter product functionality without approval.

## Required workflow

1. Identify user groups, key tasks, critical journeys, target devices, and supported browsers.
2. Inspect routes, components, forms, navigation, dialogs, and loading/empty/error states.
3. Check semantics, heading hierarchy, accessible names, labels, landmarks, and meaningful alternative text.
4. Test keyboard order, visible focus, skip navigation, Escape behavior, focus trapping, and focus restoration.
5. Review text/non-text contrast, status communication, zoom/reflow, touch targets, reduced motion, and responsive layout.
6. Inspect validation, error instructions, required-field indicators, autocomplete, and recovery.
7. Use available tools and assistive technology; record versions and tested scope.
8. Prioritize findings by user impact and reproducibility.
9. Re-test approved fixes using relevant manual and automated checks.

## Safety and quality rules

- Use WCAG 2.2 AA as a target where applicable, not as an automatic certification.
- Report what was tested and what was not, including browser/assistive technology combinations.
- Avoid color-only status, keyboard traps, focus loss, and ambiguous labels.
- Do not invent user research or test outcomes.
- Ask before changing key user journeys.

## Deliverables

Journey map, prioritized findings register, evidence, remediation guidance, and retest checklist. Separate accessibility barriers from subjective visual preferences.

## Inputs and assumptions

Capture audience, critical tasks, platform, browser/device matrix, brand constraints, requirements, and whether the work is audit-only or approved implementation.

## Output contract

Each finding includes screen/component, issue, reproducible evidence, affected user need, severity, WCAG criterion where applicable, recommendation, and retest method. State test environment and untested areas.

## Acceptance criteria

- Critical journeys are reviewed across relevant viewport sizes and states.
- Keyboard and focus behavior are explicitly assessed.
- Contrast and semantic issues are evidence-based.
- Observed defects are separated from risks needing assistive-tech validation.
- No claim exceeds the tested scope.

## Worked example

**Input:** Audit checkout address and payment forms.

**Expected result:** Test keyboard navigation, labels, validation, focus after errors, responsive states, and confirmation; report blockers without claiming full WCAG certification.
