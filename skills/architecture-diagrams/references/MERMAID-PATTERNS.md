# Mermaid Patterns for Web Application Architecture

## General rules

- Mermaid text is the canonical editable source unless the user asks for another notation.
- Use stable alphanumeric IDs; keep display labels readable and concise.
- Add a short title and purpose outside the code block.
- Include [PROPOSED], [INFERRED], or [UNKNOWN] in labels when a diagram may be read separately from its evidence register.
- Use relationship labels to clarify intent and direction.
- Do not use color as the only evidence/trust indicator.
- Keep each view focused; split complex systems by journey, boundary, or subsystem.
- Avoid experimental Mermaid syntax for required deliverables. Prefer widely supported flowchart, sequenceDiagram, erDiagram, and stateDiagram-v2.

## 1. System context / container-style flowchart

    flowchart LR
      visitor[Visitor]
      customer[Authenticated Customer]
      web[Web Application]
      payment[External Payment Provider]
      mail[Email Provider]
      visitor -->|Browses public pages| web
      customer -->|Uses dashboard| web
      web -->|Initiates payment| payment
      web -->|Requests notification| mail

For an existing project, include only external systems and flows supported by evidence. In Greenfield, title the view Proposed and mark unconfirmed providers as generic placeholders.

## 2. Frontend route hierarchy

    flowchart TD
      root[Website]
      root --> home[Home]
      root --> pricing[Pricing]
      root --> auth[Account]
      auth --> login[Sign in]
      auth --> app[Dashboard]
      app --> settings[Settings]

Do not imply role-based authorization merely from a route being nested under an account/dashboard branch.

## 3. Sequence / request flow

    sequenceDiagram
      actor User
      participant UI as Browser UI
      participant API as Application API
      participant Auth as Authorization
      participant Service as Booking Service
      participant DB as Data Store
      User->>UI: Submit booking request
      UI->>API: POST /bookings
      API->>Auth: Check identity and resource permission
      Auth-->>API: Allowed
      API->>Service: Create booking
      Service->>DB: Persist booking
      DB-->>Service: Booking record
      Service-->>API: Result
      API-->>UI: Success response
      UI-->>User: Confirmation

This is a structural pattern, not a claim that every application has a separate authorization service. Collapse participants that are not separate in the actual system. Add failure branches for relevant paths.

## 4. Entity relationship diagram

    erDiagram
      WORKSPACE ||--o{ MEMBER : contains
      WORKSPACE ||--o{ PROJECT : owns
      MEMBER ||--o{ PROJECT : creates
      WORKSPACE {
        string id PK
        string name
      }
      MEMBER {
        string id PK
        string workspace_id FK
      }
      PROJECT {
        string id PK
        string workspace_id FK
        string created_by FK
      }

Use actual entity names and keys for As-Is. This is illustrative only. Do not invent fields, cardinality, constraints, or tenant isolation.

## 5. Business state machine

    stateDiagram-v2
      [*] --> Draft
      Draft --> Pending: Submit
      Pending --> Approved: Approve
      Pending --> Rejected: Reject
      Approved --> Completed: Fulfil
      Rejected --> [*]
      Completed --> [*]

Transitions must come from code/requirements. Show guards and recovery paths when relevant. Do not assume a business lifecycle from status names alone.

## 6. Trust boundaries

    flowchart LR
      subgraph untrusted["Untrusted browser boundary"]
        browser[Browser / User Input]
      end
      subgraph app["Application trust boundary"]
        ingress[HTTP Entry]
        authz[Server-side Authorization]
        domain[Domain Logic]
      end
      subgraph data["Data boundary"]
        store[(Application Data Store)]
      end
      browser -->|HTTPS request| ingress
      ingress --> authz
      authz -->|Allowed request| domain
      domain -->|Authorized read/write| store

Use only boundaries/enforcement points supported by evidence or marked Proposed. Never make security claims based on this shape alone.

## 7. Async / webhook flow

    flowchart LR
      provider[External Provider]
      webhook[Webhook Handler]
      verify[Signature / Event Validation]
      queue[(Message Queue)]
      worker[Background Worker]
      store[(Application Store)]
      provider -->|Callback| webhook
      webhook --> verify
      verify -->|Accepted event| queue
      queue --> worker
      worker --> store

Do not include signature verification, queues, retry behavior, or dead-letter handling unless implemented or explicitly proposed. Include idempotency and duplicate-delivery behavior when relevant.

## 8. Deployment view

    flowchart TB
      user[User Browser]
      cdn[CDN / Edge]
      app[Web Application Runtime]
      db[(Managed Data Store)]
      user --> cdn
      cdn --> app
      app --> db

This is a generic proposed shape. For As-Is, verify actual hosting/IaC/runtime evidence. Distinguish local, preview, staging, and production. A configuration file does not prove a service is currently deployed.

## Pattern adaptation

Every code block above is illustrative, not a default architecture. Remove participants not present, add real boundaries, and label all proposed elements. If the application has a monolithic server, do not create separate API/service deployments merely to make the diagram look layered.
