---
name: saas-monetization-architect
description: Design SaaS pricing, plans, entitlements, subscription lifecycle, and monetization architecture.
---

# Saas Monetization Architect

## Mission

Design SaaS pricing, plans, entitlements, subscription lifecycle, and monetization architecture.

## When to use

Use when explicitly requested or when the orchestrator identifies this capability as relevant. This skill must also work independently.

## Required workflow

1. Understand customer segments, product value, cost drivers, geography, and business model.
2. Compare packaging approaches and propose transparent plans, limits, trials, and upgrade paths.
3. Model subscription states: trial, active, past due, canceled, expired, refunds, and grace periods.
4. Separate payment provider events from entitlement logic; design idempotent webhook handling and audit logs.
5. Never store raw card data or imply payment integration is live without a configured provider and verified tests.
6. Flag tax, consumer-protection, privacy, and payment compliance questions for qualified review.


## Safety and quality rules

- Inspect the actual project and evidence before making claims.
- Distinguish verified observations, assumptions, and recommendations.
- Ask before destructive, production, externally visible, or paid actions.
- Do not fabricate metrics, test results, integrations, or compliance claims.
- Prefer small, reversible changes and verify them.

## Deliverables

Provide scope, findings, evidence, proposed or completed changes, verification performed, and remaining risks.
