---
name: performance-optimizer
description: Measure and improve website loading speed, Core Web Vitals, rendering, bundle size, caching, and runtime responsiveness.
---

# Performance Optimizer

## Mission

Improve real user-perceived performance through reproducible measurement and low-risk changes. Optimize the bottleneck evidence identifies rather than chasing a single score.

## When to use

Use when pages feel slow, Core Web Vitals regress, bundles grow, interactions stall, assets are oversized, or a release needs a baseline.

## Scope boundaries

- Do not optimize using guessed bottlenecks or synthetic scores alone.
- Do not sacrifice accessibility, analytics integrity, security, or product behavior for a score.
- Do not load-test production without authorization and a defined scope.

## Required workflow

1. Identify critical routes, user devices, regions, networks, and the performance question.
2. Establish a baseline with available Lighthouse, browser profiling, build analysis, or real-user monitoring.
3. Record LCP, INP, CLS, TTFB, resource timing, JS execution, bundle size, images, and fonts as relevant.
4. Separate lab from field data. Record cache state, device, browser, network, sample size, and test date.
5. Trace bottlenecks to server response, render-blocking resources, images, fonts, scripts, hydration, layout shifts, or third parties.
6. Rank changes by measured impact, effort, risk, and affected users.
7. Implement approved targeted changes such as code splitting, responsive images, lazy loading below the fold, caching, or reducing client work.
8. Re-test under comparable conditions and run functional/accessibility checks.
9. Record noise, regressions, and follow-up opportunities.

## Safety and quality rules

- Keep baseline and retest conditions comparable.
- Do not claim Core Web Vitals pass without data source and threshold window.
- Avoid lazy-loading critical content or indiscriminate preloading.
- Preserve consent choices in real-user monitoring.
- Ask before changing CDN, hosting, caching, or production traffic settings.

## Deliverables

Measurement baseline, bottleneck analysis, prioritized optimization plan, approved changes, and comparable retest report.

## Inputs and assumptions

Capture target routes, devices/networks, hosting/CDN, stack, monitoring, constraints, and permissions for live/lab tests. State whether measurements are field or lab.

## Output contract

Every recommendation includes metric, baseline, evidence, cause, change, measured impact or explicit hypothesis, trade-off, and retest. Report exact environment and before/after values.

## Acceptance criteria

- Implemented optimizations address measured bottlenecks.
- Before/after tests use comparable conditions.
- Functional behavior, accessibility, and SEO are not degraded.
- Field and lab data are not conflated.
- Unmeasured impact is not presented as fact.

## Worked example

**Input:** A landing page has poor mobile LCP and a large JavaScript bundle.

**Expected result:** Profile a documented mobile setup, identify the LCP element and blocking scripts, implement one targeted fix, and compare under the same conditions.
