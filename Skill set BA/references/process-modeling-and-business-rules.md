# Process modeling and business rules

## Contents

1. Choose a model
2. Process scope and inventory
3. BPMN discipline
4. As-is and to-be modeling
5. Value-stream analysis
6. Business rules
7. Decision and state models
8. CRUD, events, and controls
9. Validation checklist

## 1. Choose a model

| Question | Model |
| --- | --- |
| Who does what and in what order? | Swimlane process/BPMN |
| Where does time or waste occur? | Value-stream map |
| How does one use case proceed? | Use case/activity flow |
| How do components exchange messages? | Sequence diagram |
| How does a record lifecycle change? | State model |
| Which conditions produce which result? | Decision table/tree or DMN |
| Who creates/reads/updates/deletes data? | CRUD matrix |
| What is inside/outside the system? | Context diagram |
| What capabilities are needed? | Capability map |

Model only the level of detail needed for the decision.

## 2. Process scope and inventory

Before modeling, define:

- process name and business outcome;
- trigger/start and end outcome;
- customer/actor;
- scope boundaries;
- owner;
- inputs/outputs;
- systems and data;
- volume/frequency;
- known variants.

Use verb-object activity names such as “Validate purchase order” rather than department names.

## 3. BPMN discipline

Use BPMN concepts consistently:

- pool: participant/organization boundary;
- lane: role or responsibility within a participant;
- task: atomic work at the modeled level;
- event: something that happens, not work performed;
- gateway: branching/merging based on logic;
- sequence flow: ordering within a pool;
- message flow: communication across pools;
- data object/store: information used or produced;
- subprocess: collapsed detail with a separate model if needed.

Rules:

- name start/end events by trigger/outcome;
- label gateway questions and outgoing conditions;
- define default or “other” path;
- show timers, messages, errors, and escalation when material;
- do not connect sequence flow across pools;
- keep business-readable labels;
- pair the diagram with an annotation table for rule, data, SLA, and exception detail.

Mermaid can communicate a process but is not a full BPMN renderer. State when the diagram is BPMN-inspired rather than standards-conformant.

## 4. As-is and to-be modeling

As-is:

- model actual work, including manual workaround;
- mark pain, delay, rework, error, control, and system boundary;
- attach evidence and metric baseline.

To-be:

- show changed steps, automation, roles, and decisions;
- mark unchanged steps and transition/manual fallback;
- connect every change to a gap, requirement, or objective;
- identify new failure and support paths.

Do not overwrite the as-is model with the to-be model. Preserve comparison.

## 5. Value-stream analysis

For each step capture:

| Step | Value to customer | Process time | Wait time | First-pass quality | Rework | WIP/queue | Owner |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |

Classify:

- value-adding;
- necessary non-value-adding;
- avoidable waste.

Look for delay, handoff, duplicate entry, overprocessing, waiting, defects, unused capability, and excess inventory/WIP. Validate measured versus estimated time.

## 6. Business rules

Classify rules:

- definition/term;
- calculation/derivation;
- constraint/prohibition;
- eligibility/classification;
- authorization;
- validation;
- temporal/scheduling;
- state transition;
- aggregation/inclusion;
- exception/override.

Rule contract:

| Attribute | Detail |
| --- | --- |
| ID/name | Stable and meaningful |
| Statement | Atomic, declarative rule |
| Conditions | Complete input predicates |
| Outcome | Result/action/value |
| Scope | Product, channel, role, environment, date |
| Priority | Precedence when rules overlap |
| Exception | Authorized exception and handling |
| Source/owner | Policy, stakeholder, source schema |
| Effective period | Start/end/version |
| Examples | Positive, negative, boundary |
| Traceability | Requirements, AC, tests, metrics |

Keep volatile policy in configurable rules when appropriate, but do not assume configurability without scope.

## 7. Decision and state models

Decision table:

- define inputs and allowed values;
- make rows mutually exclusive or define priority;
- cover all intended combinations;
- include unknown/null/other;
- assign one result per rule unless multiple outputs are intentional;
- test every row.

State model:

| State | Business meaning | Entry event/guard | Allowed actions | Exit/next state | Mutability | Terminal? |
| --- | --- | --- | --- | --- | --- | --- |

Validate:

- initial and terminal states;
- invalid transition behavior;
- permission and guard;
- atomicity/failure;
- duplicate/idempotent event;
- timeout/expiration;
- cancellation versus deletion;
- history/audit.

## 8. CRUD, events, and controls

Use a CRUD matrix to reveal ownership and missing actions:

| Role/system × entity | Create | Read | Update | Delete/Cancel | Approval |
| --- | --- | --- | --- | --- | --- |

For event-driven behavior define:

- business event and producer;
- payload/key;
- precondition;
- consumer;
- expected response;
- ordering;
- duplicate/retry;
- late event;
- failure and monitoring.

For controls define prevention, detection, correction, owner, evidence, and exception.

## 9. Validation checklist

- Are start, end, scope, and owner explicit?
- Are role and system responsibilities separated?
- Does every gateway have exhaustive paths?
- Are exceptions and manual fallback represented?
- Do model labels match the glossary?
- Are rule branches consistent with state and permission models?
- Are as-is pain points evidenced?
- Does every to-be change trace to a need?
- Are data inputs/outputs and source ownership clear?
- Is the model readable by both business and delivery stakeholders?
