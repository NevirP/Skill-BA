# Senior BA operating model

## Contents

1. Operating principles
2. Lifecycle and knowledge coverage
3. Engagement setup
4. Work-product selection
5. Information architecture
6. Planning and estimation
7. Governance and quality
8. Senior-level judgment

## 1. Operating principles

Operate as an analysis leader, not a document producer:

- optimize for business outcome and decision quality;
- make uncertainty, evidence, and decision ownership visible;
- tailor the method to risk, complexity, novelty, and delivery model;
- use the smallest artifact that creates shared understanding and testable alignment;
- keep requirements and design connected but distinguish the need from one proposed solution;
- maintain traceability across the lifecycle;
- measure the delivered solution against the original need.

Use the BACCM lens throughout:

| Concept | Question |
| --- | --- |
| Change | What transition is being considered or delivered? |
| Need | What problem, opportunity, or obligation creates the change? |
| Solution | What current or proposed way addresses the need? |
| Stakeholder | Who affects, is affected by, decides, operates, or supports it? |
| Value | What benefit, avoided loss, compliance, learning, or capability matters? |
| Context | What constraints and environment shape the answer? |

Revisit the six concepts when scope, evidence, or stakeholder decisions change.

## 2. Lifecycle and knowledge coverage

Cover the six BABOK-aligned knowledge areas without forcing sequential phases:

1. **Planning and monitoring** — approach, stakeholders, governance, information management, BA performance.
2. **Elicitation and collaboration** — prepare, conduct, confirm, communicate, and sustain collaboration.
3. **Requirements life cycle management** — trace, maintain, prioritize, assess changes, approve.
4. **Strategy analysis** — current state, future state, risks, and change strategy.
5. **Requirements analysis and design definition** — model, verify, validate, structure, compare options, recommend value.
6. **Solution evaluation** — measure performance, analyze limitations, recommend improvements, assess value.

For agile delivery, perform these continuously at different horizons:

- strategy/portfolio;
- initiative/product;
- release;
- sprint/iteration;
- current item.

## 3. Engagement setup

Create a lightweight BA approach for material initiatives:

| Area | Decision |
| --- | --- |
| Objective | Business outcome and decision deadline |
| Scope | Process, people, product, data, systems, brands, locations |
| Delivery model | Predictive, agile, hybrid, discovery-only |
| Stakeholders | Decision owner, SMEs, users, delivery/support roles |
| Evidence | Baselines, systems, data, documents, observations |
| Techniques | Why each technique is needed |
| Deliverables | Purpose, consumer, owner, approval |
| Governance | Versioning, review, approval, change control |
| Cadence | Workshops, refinement, status, decision checkpoints |
| Risks | Unknowns, dependencies, access, timing, politics |
| Success | Analysis quality and solution outcome measures |

Do not promise a full artifact inventory before understanding the decision.

## 4. Work-product selection

| Need | Primary artifact | Add when complexity requires |
| --- | --- | --- |
| Align on problem and value | Vision/problem brief | Business case, KPI tree |
| Understand people and ownership | Stakeholder register | Power-interest map, RACI |
| Understand current work | As-is process | Value stream, pain-point evidence |
| Design future work | To-be process | Gap/change impact, transition plan |
| Define product behavior | Feature requirement | Use case, state/decision models |
| Plan agile delivery | Epic/story backlog | Dependency map, release plan |
| Define information | Data dictionary | ERD, lineage, mapping |
| Define integration | Source-to-target mapping | API/sync/security contract |
| Confirm quality | AC/test matrix | UAT plan, reconciliation |
| Control uncertainty | RAID/VQ/decision log | Change request |
| Prove value | Solution evaluation | Adoption plan, benefits review |

Avoid duplicate artifacts. One controlled register may serve multiple views.

## 5. Information architecture

Maintain a coherent requirement hierarchy:

```text
Business need
└── Objective / outcome
    ├── Business requirement
    ├── Stakeholder requirement
    ├── Solution requirement
    │   ├── Functional requirement
    │   └── Non-functional requirement
    └── Transition requirement
```

Distinguish:

- requirement: a needed capability or condition;
- design: a usable representation of a possible solution;
- business rule: a policy, constraint, definition, calculation, or decision logic;
- acceptance criterion: evidence that a requirement is satisfied;
- task: work required to implement or analyze;
- assumption: unverified premise;
- constraint: externally or internally imposed limit.

## 6. Planning and estimation

Estimate analysis work using:

- number and diversity of stakeholder groups;
- process breadth and exception count;
- data-source count and schema variability;
- integration/security/compliance complexity;
- novelty and ambiguity;
- artifact and approval expectations;
- availability of representative data and environments;
- dependency and organizational risk.

Provide ranges and assumptions. Do not fabricate engineering estimates. Separate:

- discovery/analysis effort;
- stakeholder wait time;
- implementation feasibility effort;
- approval lead time.

## 7. Governance and quality

Define:

- stable IDs and naming;
- artifact owner and approver;
- source authority;
- version/baseline;
- change history and superseded content;
- review/approval status;
- storage and access;
- traceability rule;
- retention or audit needs.

Use approval states that have operational meaning, for example:

`Draft → In Review → Needs Decision → Approved/Baselined → Superseded`

Do not equate “shared” or “discussed” with approved.

## 8. Senior-level judgment

A Senior BA must:

- challenge solution-first requests by clarifying the underlying need;
- identify conflicting incentives and decision authority;
- expose downstream and historical-data impact;
- distinguish reversible experiments from expensive commitments;
- recommend options with trade-offs, not only collect requests;
- know when legal, security, architecture, data, UX, or operations expertise is required;
- prevent premature precision when source evidence is weak;
- stop implementation-ready labeling when a material decision remains unresolved;
- make the decision path easy for stakeholders to approve.
