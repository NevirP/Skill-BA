# QA and change management

## Contents

1. Choose the artifact
2. Feature/change ticket
3. Bug ticket
4. Acceptance and test design
5. Data validation
6. Impact analysis
7. Release and rollout
8. Definition of Ready and Done

## 1. Choose the artifact

| Need | Artifact |
| --- | --- |
| New behavior or logic | Feature/change ticket plus AC |
| Existing behavior fails accepted expectation | Bug ticket |
| Source/target data mismatch | Data issue with reconciliation evidence |
| Unclear business rule | Decision note/open question before implementation |
| Cross-module change | Requirement plus impact matrix and regression scope |

Do not label a behavior as a bug unless expected behavior is evidenced.

## 2. Feature/change ticket

Keep the ticket implementation-ready:

1. Title
2. Objective
3. Context/current behavior
4. Scope
5. Target behavior
6. Business rules
7. UI/system changes
8. Data/source changes
9. Acceptance criteria
10. Impact/regression
11. Dependencies/open questions

Write context around the business or integration need. Put exhaustive field rationale and mapping in a linked mapping artifact when the ticket would become unreadable.

Title pattern:

> `[Module] Add/update [capability] for [business outcome]`

## 3. Bug ticket

Include:

- concise symptom;
- environment, organization/brand and affected flow;
- precondition and test data;
- exact steps;
- actual result;
- expected result with evidence;
- frequency and scope;
- impact/severity rationale;
- workaround, if confirmed;
- sample IDs/URLs without secrets;
- screenshots/log references;
- regression note.

Separate diagnosis from observed fact. Use “likely cause” only when not confirmed.

When two entry points should create the same record but only one uses a legacy flow, state:

- which flow succeeds;
- which flow fails;
- resulting orphaned/missing/incompatible record;
- user impact;
- safe workaround;
- target alignment to the current process.

Do not imply that the user missed a step when evidence shows a system-flow issue.

## 4. Acceptance and test design

Create a compact scenario matrix:

| ID | Scenario | Preconditions/data | Action | Expected result | Level |
| --- | --- | --- | --- | --- | --- |

Cover:

- happy path;
- each business-rule branch;
- minimum/maximum/boundary;
- null and missing source field;
- duplicate/retry;
- unauthorized/read-only;
- status transition;
- integration delay/failure;
- historical record;
- saved report and export;
- unchanged path regression.

Match acceptance criteria to user-observable or data-verifiable results. Avoid implementation details unless they are part of the contract.

## 5. Data validation

For ingestion or metric changes, verify at four layers:

1. Source: sample record/API/report.
2. Raw/staging: received fields, types and timestamps.
3. Canonical model: transformation, keys and statuses.
4. Product surface: report/UI/export/API result.

Recommended checks:

- count by grain;
- required-field null rate;
- uniqueness and referential integrity;
- status distribution;
- sum and spot-check;
- date/timezone;
- incremental update;
- canceled/deleted record;
- late-arriving record;
- re-run idempotency.

## 6. Impact analysis

Use:

| Area | Impact | Required action | Owner | Regression |
| --- | --- | --- | --- | --- |
| UI |  |  |  |  |
| Backend/business logic |  |  |  |  |
| Data model/ETL |  |  |  |  |
| API/integration |  |  |  |  |
| Dashboard/report |  |  |  |  |
| Filter/sort/export |  |  |  |  |
| Saved/custom report |  |  |  |  |
| Permissions/audit |  |  |  |  |
| Historical data |  |  |  |  |
| Documentation/support |  |  |  |  |

For shared metrics, inspect every module consuming the field, not only the page named in the request.

## 7. Release and rollout

Clarify:

- feature flag or brand/platform scope;
- migration/backfill;
- behavior for old records;
- deployment sequence across ETL/backend/frontend;
- monitoring and reconciliation;
- rollback or disable path;
- customer communication;
- support owner;
- success and failure signals.

## 8. Definition of Ready and Done

Ready:

- objective and scope approved;
- source/evidence available;
- business rules non-contradictory;
- data dependency and owner confirmed;
- AC testable;
- open blockers assigned.

Done:

- implementation meets AC;
- data reconciled;
- regression passed;
- migration/backfill completed where needed;
- monitoring active;
- documentation and decision log updated;
- stakeholder acceptance recorded.
