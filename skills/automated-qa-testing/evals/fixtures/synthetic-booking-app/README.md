# Synthetic Booking Web App Fixture

## Purpose and trust boundary
A deliberately small fictional web application for QA discovery and local API testing. It is not production-ready, not an authentication reference, and not evidence about an external website. It uses Python standard library only, in-memory synthetic records, no persistent storage, and no outbound network requests. The server binds to 127.0.0.1 only. Never expose it on a LAN or public interface.

## Behaviors
- Accessible local UI: labeled identity selector, booking form, status region and booking list.
- Health endpoint and JSON API.
- Two synthetic tenant identities.
- Server-side tenant filtering for list/read.
- Required title/date validation.
- Idempotency replay returns original record; same key with a different payload is rejected.
- No real identity, mail, payment, storage, webhook, analytics or AI integrations.

Hard-coded demo bearer tokens are fictional fixture credentials only. Never copy this pattern into a real application.

## Run locally
From repository root:
```sh
python skills/automated-qa-testing/evals/fixtures/synthetic-booking-app/app.py --port 8765
```
Open http://127.0.0.1:8765/ then stop with Ctrl+C. Do not change the host to 0.0.0.0.

## Run automated checks
```sh
python -m unittest discover -s tests -p "test_automated_qa_testing.py" -v
```
The root test starts an ephemeral server on an OS-assigned port and reliably shuts it down. It does not install dependencies or require a browser.

## Invariants
1. Unauthenticated users cannot list bookings.
2. An identity sees only bookings belonging to its tenant.
3. Invalid title/date input does not create a record.
4. Repeating tenant/key/payload returns the original record.
5. Reusing a key with a different payload is rejected.
6. The fixture serves only local HTTP and has no external side effects.

API/HTTP fixture tests are not browser E2E, cross-browser, visual, accessibility certification or real-app validation. Those require separate runtime evidence.
