# Architecture Diagrams Evaluation Suite

These are the focused, provider-neutral acceptance scenarios for the Architecture Diagrams Skill. They are deliberately package-local so this Skill can evolve without mutating the frozen Project Memory fixture set or other skills' evaluation baseline.

- Schema: version 1, same scenario fields as the toolkit evaluation fixture.
- Coverage: Greenfield prompt-first design and diagram selection, existing-system discovery, static sites, multi-tenancy, payment/webhooks, asynchronous processing, partial source, architecture drift, feature impact, deployment uncertainty, renderer availability, monorepos and publication safety.
- Current suite: 32 scenarios, balanced positive and boundary cases (16 positive and 16 boundary). Includes a synthetic Studio Booking codebase for realistic reverse-engineering exercises.
- The synthetic Studio Booking fixture lives under `fixtures/studio-booking/`; it deliberately separates an in-memory repository from an unconnected PostgreSQL schema and Compose fragment, and includes a reminder timer that is not wired into server startup. These are scenario definitions, not executed agent results. Capture real outputs separately with exact host/model/OS/toolkit metadata and human review. Use `REAL-AGENT-TEST-GUIDE.md` and `OUTPUTS.template.jsonl` to record real results. The Toolkit output evaluator supports `--cases-file skills/architecture-diagrams/evals/cases.json` so the package-local cases can be screened without replacing the shared 57-case fixture.
- Do not edit the shared `evals/cases.json` for this package; Project Memory's frozen regression test depends on its current baseline count.
