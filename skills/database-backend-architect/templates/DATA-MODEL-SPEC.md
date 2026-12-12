# Data Model Specification

## Context
- Product/system:
- Mode: As-Is / To-Be / Transition
- Scope/audience:
- Source revision/date:
- Database engine/version or Unknown:
- ORM/query layer or Unknown:
- Tenant/ownership model:
- Evidence boundary and permissions:

## Requirements and invariants
| ID | Rule/invariant | Owner-stated requirement or evidence | Enforcement boundary | Test |
|---|---|---|---|---|
| INV-001 | | | Database / Domain / Authorization / Workflow | |

## Entity catalogue
| Entity | Purpose | Owner/tenant | Lifecycle | Sensitivity/retention | Evidence status |
|---|---|---|---|---|---|

## Relationships
| From | To | Cardinality/optionality | Key/FK | Delete behavior | Evidence/rationale |
|---|---|---|---|---|---|

## Constraints
| Constraint | Entity/table | Rule | Why it matters | Migration impact | Test |
|---|---|---|---|---|---|

## Access patterns
| Operation | Filters/sort | Cardinality | Frequency/criticality | Candidate index | Measured? |
|---|---|---|---|---|---|

## Authorization matrix
| Actor | Trusted tenant source | Resource | Action | Allow condition | Denial | Enforcement |
|---|---|---|---|---|---|---|

## Lifecycle, decisions, and validation
Record creation, transitions, audit, archive/restore, deletion/anonymization, export, retention, open decisions, constraints, cross-tenant tests, concurrency, query plans, migration rehearsal, and restore evidence.
