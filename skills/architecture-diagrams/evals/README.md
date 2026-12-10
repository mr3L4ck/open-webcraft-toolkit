# Architecture Diagrams Evaluation Suite

These are the focused, provider-neutral acceptance scenarios for the Architecture Diagrams Skill. They are deliberately package-local so this Skill can evolve without mutating the frozen Project Memory fixture set or other skills' evaluation baseline.

- Schema: version 1, same scenario fields as the toolkit evaluation fixture.
- Coverage: Greenfield design, existing-system discovery, static sites, multi-tenancy, payment/webhooks, asynchronous processing, partial source, architecture drift, feature impact, deployment uncertainty, renderer availability, monorepos and publication safety.
- Current suite: 26 scenarios, balanced positive and boundary cases.
- These are scenario definitions, not executed agent results. Capture real outputs separately with exact host/model/OS/toolkit metadata and human review.
- Do not edit the shared `evals/cases.json` for this package; Project Memory's frozen regression test depends on its current baseline count.
