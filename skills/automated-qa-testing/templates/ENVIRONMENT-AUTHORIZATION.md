# Test Environment and Authorization Record

**Owner / request:**  
**Exact target / local bind address:**  
**Environment:** Disposable local / isolated CI / shared test / staging / production  
**Approved time window:**  
**Approver / approval reference:**  

## Permitted scope
- Routes/endpoints:
- Accounts/roles/tenants:
- Synthetic data:
- Read/write/delete actions:
- Rate / concurrency:
- Providers / sandbox:
- Payments, messages, webhooks:
- Paid quota/cost cap:
- Permitted artifacts:

## Prohibited actions
Explicitly list production writes, real customer data, real payments/refunds, live outbound messages, unapproved accounts, unrelated endpoints, load tests and other forbidden actions.

## Isolation and cleanup
- Isolation boundary:
- Setup/seed command:
- Cleanup command/owner:
- Confirmation cleanup touches only generated synthetic resources:

## Stop conditions
Stop on unexpected production data, scope expansion, real outbound traffic, financial/message side effect, instability, credential exposure or authorization mismatch.

## Actual execution record
- Actual target and actions:
- Actions not performed:
- Cleanup result:
- Deviations / incident:
- Evidence location:
