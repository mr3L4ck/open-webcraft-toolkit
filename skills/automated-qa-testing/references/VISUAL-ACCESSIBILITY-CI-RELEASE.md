# Visual, Accessibility, CI, and Release QA

## Visual regression
Require an approved trusted baseline, exact browser/version, viewport, OS/font, locale/time, stable synthetic data, network and animation controls. Mask only documented irrelevant dynamic regions. Classify diffs as intended, unintended, environment-driven or unresolved. Human review is required for baseline updates. A screenshot capture alone is not visual comparison; without a comparator/baseline report NOT RUN.

## Accessibility
Combine automated checks with manual keyboard and assistive-technology review. Consider heading/landmark structure, accessible names, labels/instructions/errors, focus order/visibility, dialogs, contrast, zoom/reflow, target size, reduced motion and dynamic announcements. Report route/state coverage, scanner/version/ruleset, exclusions and manual techniques. Automated scan output is not WCAG certification.

## CI strategy
Inspect existing required checks, workflows, runner matrix, services, secrets references, artifacts and failure history. Never change gates without approval. A staged strategy may include:
1. PR fast checks: type/build/lint and unit/component.
2. PR integration/API and selected critical E2E.
3. Scheduled broad browser, heavier integration, visual and accessibility checks.
4. Pre-release regression and approved sandbox checks.
5. Post-deploy smoke using read-only or explicitly approved actions.

Classify every check required, advisory, blocked or not configured. Never downgrade a required gate, add allow-failure, mute a failure or change branch protection to force green CI.

## Release recommendation
Base recommendations on declared exit criteria and observed evidence. State exact revision/run, critical journeys, data/authorization invariants, flakes/failures, rollback readiness if relevant, and untested areas. The owner retains the release decision. A passing unit suite alone does not establish release safety.

## Evidence retention
Keep useful privacy-safe traces, screenshots, logs and reports. Redact credentials and sensitive values before artifact upload. Record exact local paths/links and retention where known. Never commit tokens, cookies, customer data or production dumps.
