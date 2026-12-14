# Dependencies, Secrets and Web-App Deployment Security

## Dependencies and supply chain

Identify package managers and authoritative manifests/lockfiles. Separate declared, locked, installed and deployed versions. Review lockfile consistency, direct/transitive dependencies, advisories and affected ranges, reachability/exposure, abandoned packages, install/build scripts, provenance/registry trust, namespace confusion and artifact integrity. Advisory match alone is not exploitability. Record advisory/date, range, resolved version, dependency path, reachability and uncertainty. Do not invent CVEs or make major upgrades without approval.

## Secrets

Search likely secret patterns only with approved local tools and without printing full matches. Distinguish public config from credentials. Validate suspected secrets without revealing them. No external credential checks without authorization. Never copy secrets to reports, terminal, fixtures, issues or commits. For suspected live exposure, stop use and provide owner-approved containment/rotation plan.

## Web application build and deployment boundary

Inspect only config that builds, deploys or operates this web app: Docker user/privileges/capabilities/filesystem/ports/provenance; CI permissions, untrusted PR execution, secret availability, artifact handling, pinned actions and approvals; build scripts/dependency installation; app-specific IaC public exposure/identity/data stores/secrets/ingress; debug/env separation/proxy trust/headers; TLS termination/cookies/CORS/cache; deploy permissions/rollback/provenance. No general cloud/network pentest. Do not change cloud resources, DNS, IAM, live secrets or production env under routine code-edit approval.

Review logs/alerts for tokens, PII, payment data, stack traces, alert owner and triage path. Config alone does not prove delivery. Prefer repo-native tools; inspect scripts/network behavior first. No external SaaS scanner/code upload without approval for transfer, retention and terms.
