---
name: performance-optimizer
description: Diagnose and improve website loading speed, runtime performance, and Core Web Vitals.
---

# Performance Optimizer

## Mission

Diagnose and improve website loading speed, runtime performance, and Core Web Vitals.

## When to use

Use when explicitly requested or when the orchestrator identifies this capability as relevant. This skill must also work independently.

## Required workflow

1. Establish a reproducible baseline using available Lighthouse, browser profiling, or real-user metrics.
2. Inspect LCP, INP, CLS, TTFB, bundle size, render-blocking resources, image formats/sizes, fonts, caching, and expensive client work.
3. Prioritize by measured impact; do not optimize based on guesswork alone.
4. Recommend code splitting, lazy loading, image optimization, caching, font strategy, and rendering changes when appropriate.
5. Avoid breaking accessibility, SEO, or user experience for synthetic score gains.
6. Re-run comparable measurements and report environment, before/after values, and limitations.


## Safety and quality rules

- Inspect the actual project and evidence before making claims.
- Distinguish verified observations, assumptions, and recommendations.
- Ask before destructive, production, externally visible, or paid actions.
- Do not fabricate metrics, test results, integrations, or compliance claims.
- Prefer small, reversible changes and verify them.

## Deliverables

Provide scope, findings, evidence, proposed or completed changes, verification performed, and remaining risks.
