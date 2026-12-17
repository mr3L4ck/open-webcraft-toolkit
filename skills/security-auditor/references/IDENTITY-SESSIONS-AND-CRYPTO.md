# Identity, Sessions and Cryptography

Map registration/invitation, login, MFA where applicable, recovery, identity changes, logout, disablement and privileged flows. Identify actual identity-provider boundaries.

Review server-side verification, abuse controls, MFA recovery/step-up, reset-token entropy/expiry/one-time use, enumeration, session rotation/revocation, cookie Secure/HttpOnly/SameSite, OAuth/OIDC issuer/audience/redirect URI/nonce/state and authorization-code handling. Do not spray passwords, guess OTPs, phish or take over real accounts; use owner-created synthetic identities.

Inspect identifier entropy, rotation, server-side invalidation, idle/absolute timeout, token exposure, CSRF for cookie-authenticated state changes, logout/cache behavior and proxy HTTPS termination. Source configuration is not proof of deployed headers.

For JWT/federation, establish algorithm allowlist, signature verification, issuer, audience, expiry, not-before, subject, purpose separation and key rotation. Never forge production tokens.

Review password hashing, key handling, logging, maintained algorithms, randomness, transport, encryption/rotation and backup access. Never reproduce passwords, tokens, private keys, cookies or recovery codes. Do not rotate/revoke live credentials during audit. Auth/authz/session/crypto changes require explicit approval, compatibility analysis, regression and rollback.
