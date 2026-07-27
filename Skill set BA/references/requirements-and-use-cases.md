# Requirements and use cases

## Contents

1. Intake and scope
2. Requirement types and hierarchy
3. Requirement architecture and document tailoring
4. Requirement statement quality
5. User stories
6. Use cases
7. Business rules and decision tables
8. UI and system behavior
9. Status and permissions
10. Acceptance criteria
11. Traceability
12. Review checklist

## 1. Intake and scope

Before drafting, capture:

- feature/module and business problem;
- requested change versus current behavior;
- target user and decision/action;
- triggering event and endpoint;
- included brands, channels, systems, environments and date ranges;
- evidence: screenshot, ticket, file, stakeholder decision, API documentation;
- constraints, dependencies, exclusions and rollout expectation.

If the feature name or source material is missing and precision depends on it, ask for it. Do not fill the gap with a generic feature.

If two supplied rules produce different results for the same condition:

1. Show the overlap and affected records.
2. State that implementation cannot have both behaviors.
3. Offer a recommended option with business rationale when enough context exists.
4. Identify the decision owner and exact confirmation needed.
5. Draft only non-conflicting requirements as confirmed.

The analyst may recommend; the analyst must not present the recommendation as approved merely because the user asks to “chốt” without choosing an option.

## 2. Requirement types and hierarchy

Classify before writing:

| Type | Purpose | Example shape |
| --- | --- | --- |
| Business requirement | Outcome or capability the organization needs | Reduce manual inventory reconciliation effort |
| Stakeholder requirement | Need of a role/group to achieve the outcome | Inventory Manager needs one reconciled stock view |
| Functional solution requirement | Behavior the solution must perform | System must display stock by SKU × location |
| Non-functional solution requirement | Quality or constraint | P95 response under approved load |
| Transition requirement | Temporary capability for change | Migrate historical open POs |
| Business rule | Policy/logic constraining behavior | Canceled orders are excluded from sales |

Do not mix several levels in one statement. Trace lower-level requirements to the business/stakeholder need.

## 3. Requirement architecture and document tailoring

For a full feature specification, use this order:

1. Business context
2. Objective and success measure
3. Actors
4. User story
5. Scope and out of scope
6. Preconditions
7. Trigger
8. Main flow
9. Alternate flows
10. Exception flows
11. Postconditions
12. Business rules
13. UI/UX and system behavior
14. Field and metric definitions
15. Data mapping/integration
16. Status/action matrix
17. Validation and error handling
18. Acceptance criteria
19. Impact analysis
20. Dependencies, assumptions and open questions

Tailor the depth to the request. A comment or ticket does not need all sections.

Select the document by audience and control need:

| Artifact | Use |
| --- | --- |
| Vision/BRD | Business problem, objectives, scope, stakeholders, value, high-level requirements |
| FRD/feature specification | Detailed behavior, rules, data, UI, integration, AC, impact |
| SRS | System/software requirements including interfaces and measurable NFRs |
| Epic/story | Agile planning and testable incremental value |
| Use case | Actor-system interaction with alternate/exception flows |
| Decision/rule specification | Dense conditional logic or policy |
| Mapping/data dictionary | Data contract and lineage |

Do not duplicate identical requirements across documents. Use IDs and links.

## 4. Requirement statement quality

A good requirement is:

- necessary;
- implementation-neutral at the appropriate level;
- singular/atomic;
- feasible within known constraints;
- unambiguous;
- complete enough to interpret;
- consistent with related requirements;
- objectively verifiable;
- traceable;
- prioritized and owned.

Write the obligation as:

> The [actor/system] must [single capability or behavior] [condition/measure].

Use condition patterns when helpful:

- Ubiquitous: `The system must [response].`
- Event-driven: `When [event], the system must [response].`
- State-driven: `While [state], the system must [response].`
- Unwanted condition: `If [failure/undesired condition], the system must [response/recovery].`
- Optional feature: `Where [feature/scope applies], the system must [response].`

Avoid:

- vague terms: fast, easy, flexible, robust, seamless, appropriate;
- escape clauses: as applicable, where possible, if needed;
- passive actorless statements;
- `and/or` ambiguity;
- combining behavior, rationale, design, and test in one sentence;
- undefined pronouns or comparative terms such as “better” or “latest”;
- negative requirements when a positive required behavior can be stated.

Keep rationale and acceptance evidence beside the requirement, not embedded in its obligation.

Do not fill specification gaps with assumed defaults for timezone, rounding, null display/order, error fallback, historical recomputation, or lifecycle behavior. Mark each as proposed or open. A material unknown blocks an implementation-ready disposition even when the rest of the document is complete.

## 5. User stories

Use:

> As a [confirmed role], I want [capability], so that [business outcome].

Avoid:

- UI-only outcomes such as “so that I can click the button”;
- generic roles such as “user” when a business actor is known;
- multiple independent goals in one story;
- technical implementation as the business outcome.

Add acceptance criteria or a use case when the story contains conditions, calculations, state transitions, or integration behavior.

## 6. Use cases

Write user actions and system responses as paired steps.

| Step | User action | System response |
| --- | --- | --- |
| 1 | Actor performs a confirmed action | System validates, processes and displays a defined result |

Rules:

- Start from a named precondition and trigger.
- End with a business-relevant postcondition.
- Show what the actor does next; do not stop at passive viewing if the purpose is operational.
- Do not add a CTA, page, tab or confirmation modal not shown in the evidence.
- Number alternate flows by the main step they branch from.
- State where each alternate or exception flow returns or ends.
- Keep system batch jobs or ETL processing out of the user flow unless visible to the actor.

For a journey across modules, distinguish:

- entry point;
- decision point;
- navigation/action;
- resulting record or updated state;
- final endpoint.

Select use-case scope around one actor goal with a business-relevant result. Avoid:

- a whole end-to-end business domain as one use case;
- one UI click as a use case when it has no independent goal;
- mixing user actions and hidden batch processing in the same actor column;
- embedding every branch in the main flow;
- using preconditions as steps or rules as postconditions.

## 7. Business rules and decision tables

Give formal rules IDs such as `BR-01`.

Each rule must define:

- condition;
- behavior or calculation;
- priority when multiple rules match;
- excluded cases;
- null/error treatment;
- effective scope;
- evidence or decision owner.

Use a decision table when there are at least two conditions:

| Rule | Condition A | Condition B | Expected result | Priority |
| --- | --- | --- | --- | --- |
| R1 | Yes | Yes | Result 1 | 1 |
| R2 | Yes | No | Result 2 | 2 |
| R3 | No | Any | Result 3 | 3 |

Check that rows are mutually exclusive and collectively cover the intended domain. If a row overlaps another, define precedence explicitly.

For date rules, never return a date where the metric is a duration. Example: if `Days on site` is required, the result normally needs a day count rather than a raw `published_at` value. Flag any mismatch for confirmation.

## 8. UI and system behavior

Specify only relevant behavior:

- location and entry point;
- displayed data and default state;
- filters, sorting, search, pagination and clear/reset;
- editable versus read-only fields;
- validation and error text intent;
- loading, empty, partial and stale states;
- confirmation and undo behavior;
- export and saved-report behavior;
- responsive or accessibility behavior when in scope.

For each changed field, check:

| Concern | Question |
| --- | --- |
| Display | Label, format, unit, null display? |
| Input | Type, required, default, min/max, precision? |
| Calculation | Grain, formula, timing, rounding? |
| Interaction | Sort, filter, group, search, export? |
| Persistence | Saved view, custom report, audit history? |
| Access | Who can view/edit? |
| Compatibility | API, old records, imports, integrations? |

“Default column unchanged” does not automatically mean sorting and export are unchanged. State them separately.

## 9. Status and permissions

Use a status/action matrix:

| Status | Meaning | Allowed actions | Entry rule | Exit rule | Data mutability |
| --- | --- | --- | --- | --- | --- |

Verify:

- every action has a valid source status;
- status transition is atomic or failure behavior is defined;
- completed/canceled records have clear read-only behavior;
- duplicate creates a new record and does not mutate the source;
- delete versus cancel semantics are explicit;
- historical and audit requirements are covered;
- permission is role-based only when confirmed.

## 10. Acceptance criteria

Use Given/When/Then for observable behavior:

> **AC-01 — Descriptive title**  
> Given [precondition and test data],  
> When [single action or event],  
> Then [specific observable result].

Cover:

- primary success;
- each decision-table branch;
- boundary values;
- null/missing values;
- invalid or duplicate input;
- status/permission restrictions;
- sort/filter/export when affected;
- upstream failure and retry when integration-related;
- historical/existing records;
- regression of unchanged behavior.

Do not write “works correctly,” “handles properly,” or “as expected” without a measurable result.

Acceptance criteria are not a restatement of the story. They define the testable boundaries of acceptance. Keep implementation tasks and Definition of Done separate.

## 11. Traceability

For large specifications, include:

| Business objective | Requirement/Rule | Acceptance criteria | Data source | Affected module |
| --- | --- | --- | --- | --- |

Every acceptance criterion should trace to a requirement or rule. Every material business rule should have at least one positive and one relevant edge-case test.

## 12. Review checklist

- Is the business problem different from the proposed solution?
- Is the primary actor confirmed?
- Are requirement levels and types correctly separated?
- Is every mandatory statement atomic and verifiable?
- Are current and target behaviors separated?
- Does every flow have a clear endpoint?
- Are actions and UI names evidenced?
- Are decision branches non-overlapping?
- Are all date and quantity units correct?
- Are defaults, nulls and errors defined?
- Are downstream reports and exports covered?
- Are assumptions and open questions visible?
