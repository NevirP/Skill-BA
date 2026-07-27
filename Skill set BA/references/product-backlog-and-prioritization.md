# Product backlog and prioritization

## Contents

1. Product and delivery alignment
2. Backlog hierarchy
3. Story quality and decomposition
4. Acceptance and readiness
5. Prioritization
6. Dependencies and sequencing
7. Refinement and ceremonies
8. Backlog health

## 1. Product and delivery alignment

Connect backlog work to:

```text
Product vision → Outcome → Initiative/Epic → Capability/Feature → Story → Acceptance → Measure
```

Before decomposing, confirm:

- target user/customer and problem;
- product/business outcome;
- scope and non-goal;
- success metric and guardrail;
- current evidence;
- product owner/decision authority;
- constraints and dependencies.

Do not create a large backlog from an unvalidated solution idea without labeling it exploratory.

## 2. Backlog hierarchy

Use the team's actual hierarchy. A practical default:

| Level | Purpose | Completion evidence |
| --- | --- | --- |
| Initiative | Strategic outcome/change | Outcome metric |
| Epic | Large user/business capability | End-to-end capability and measure |
| Feature | Cohesive product behavior | Feature AC and release result |
| Story | Small valuable increment | Story AC/DoD |
| Task | Implementation work | Task completion |
| Spike | Timeboxed learning | Decision/evidence, not production value |

Keep business requirement IDs independent from delivery-tool item IDs.

## 3. Story quality and decomposition

Write:

> As a [specific actor], I want [capability], so that [business value].

Assess INVEST:

- Independent enough to sequence;
- Negotiable in implementation;
- Valuable;
- Estimable with available understanding;
- Small enough for the team's delivery horizon;
- Testable.

Split by:

- workflow step;
- business-rule branch;
- happy path then exception;
- data variation;
- CRUD action;
- user role/permission;
- channel/platform/location;
- simple then advanced behavior;
- operational capability then automation;
- thin vertical slice across UI/API/data.

Avoid horizontal-only stories such as “build database” when no independently testable user/business value exists. Use tasks under a valuable story when appropriate.

## 4. Acceptance and readiness

Each story should identify:

- context and objective;
- actor/value;
- scope/non-scope;
- business rules;
- UI/data/integration behavior;
- acceptance criteria;
- dependencies;
- assumptions/open questions;
- analytics/monitoring when relevant.

Definition of Ready is a team policy, not a universal gate. A candidate is usually ready when:

- value and scope are understood;
- major rule conflicts are resolved;
- AC are testable;
- data/design/dependencies are sufficiently known;
- the team can estimate or confidently timebox learning;
- no known decision blocker remains.

Do not promise that generated acceptance criteria are automatically correct; validate with product, QA, and technical stakeholders.

## 5. Prioritization

Choose the simplest method that supports the decision.

### MoSCoW

Use for scope commitment:

- Must: release fails its objective/obligation without it;
- Should: important with a viable temporary workaround;
- Could: worthwhile if capacity allows;
- Won't now: explicitly deferred.

Do not label most items Must.

### RICE

Use for comparable product opportunities:

```text
RICE = Reach × Impact × Confidence / Effort
```

Define time period, unit, scale, evidence, and effort source.

### WSJF

Use for sequencing economic value where components are understood:

```text
WSJF = Cost of Delay / Job Size
Cost of Delay ≈ User/Business Value + Time Criticality + Risk Reduction/Opportunity Enablement
```

Treat scores as relative, not financial truth.

### Other lenses

- Kano: basic, performance, delight;
- value versus effort;
- risk-first or dependency-first;
- compliance/deadline;
- learning value/reversibility;
- customer commitment;
- operational severity.

Always state who owns the final priority.

## 6. Dependencies and sequencing

Classify:

- business decision;
- data/source access;
- design;
- architecture/platform;
- external vendor;
- cross-team;
- migration/backfill;
- legal/security;
- release/brand rollout.

Use:

| Item | Depends on | Type | Why | Owner | Needed by | Mitigation |
| --- | --- | --- | --- | --- | --- | --- |

Do not hide a dependency inside acceptance criteria.

## 7. Refinement and ceremonies

Backlog refinement:

1. Reconfirm outcome and priority.
2. Review evidence and current behavior.
3. Clarify actor, scope, rules, data, and exceptions.
4. Split or merge items.
5. Review dependencies, AC, NFR, and impact.
6. Estimate only when sufficiently understood.
7. Record decisions, actions, and not-ready reasons.

Sprint planning:

- BA clarifies intent, rules, dependencies, and acceptance;
- Product Owner owns ordering and goal;
- delivery team owns forecast and technical approach;
- unresolved scope-changing decisions are visible.

Review/demo:

- demonstrate business scenarios and outcomes;
- compare against AC;
- capture feedback as defect, change, question, or future idea;
- avoid treating all feedback as committed scope.

Retrospective:

- improve analysis flow, decision latency, rework, and evidence quality;
- do not use it to bypass product governance.

## 8. Backlog health

Monitor:

- outcome traceability;
- age/staleness;
- duplicates and conflicts;
- unowned blockers;
- story size;
- AC coverage;
- dependency readiness;
- ratio of planned value to defects/rework;
- decision lead time;
- delivered outcome/adoption.

Backlog volume is not a success metric.
