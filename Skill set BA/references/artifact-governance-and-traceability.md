# Artifact governance and traceability

## Contents

1. Artifact system
2. Registers
3. Traceability
4. Baselines and versions
5. Change control
6. RAID and decisions
7. Consistency management
8. Audit checklist

## 1. Artifact system

Use one authoritative home per information type:

| Information | Authoritative artifact |
| --- | --- |
| Vision/outcomes/scope | Vision or initiative brief |
| Stakeholders/engagement | Stakeholder register |
| Process | Current/future process model |
| Requirements/rules | Requirements register/specification |
| Data definitions | Data dictionary/mapping |
| Delivery scope | Backlog |
| Acceptance/tests | AC/test repository/RTM |
| Risks/issues/actions | RAID/action log |
| Decisions | Decision log |
| Changes | Change request/history |
| Value | Outcome/evaluation scorecard |

Other documents should link or present views, not create uncontrolled duplicate truth.

## 2. Registers

Requirement register fields:

- ID;
- type/level;
- statement/title;
- rationale/value;
- source;
- owner;
- priority;
- status;
- version;
- scope/release;
- dependencies;
- assumptions;
- acceptance reference;
- design/backlog/test links.

Validation-question register:

- question;
- exact decision affected;
- options if known;
- evidence;
- owner/decision authority;
- needed-by date;
- status/answer;
- affected artifacts.

Glossary:

- term;
- approved definition;
- data/UI name;
- synonyms not to use;
- source/owner;
- effective scope.

## 3. Traceability

Use forward and backward traceability:

| Need/objective | Requirement/rule | Process/design | Backlog item | AC/test | Release | Outcome |
| --- | --- | --- | --- | --- | --- | --- |

Traceability purposes:

- prove scope coverage;
- detect orphan implementation;
- assess change;
- support regression;
- show source authority;
- evaluate value.

Do not create a massive RTM when stable IDs and links can provide the same control. Use a matrix when review/export/audit needs a consolidated view.

Check:

- every Must/approved requirement has acceptance;
- every delivery item traces to an approved need or explicit enabler;
- every business rule branch has test coverage;
- every source mapping feeds a consuming requirement/metric;
- every outcome has instrumentation and owner.

## 4. Baselines and versions

Record:

- artifact title and stable identity;
- version/status;
- owner/approver;
- approved date;
- source commit/file/version when relevant;
- change summary;
- superseded version;
- effective product/brand/release scope.

Do not use filename suffix alone as approval evidence. Preserve the newest accepted baseline and mark older versions superseded.

For edits:

- preserve unrelated content;
- identify exactly changed sections/rows;
- retain formatting and formulas where possible;
- validate references and totals;
- replace the same artifact when the user expects an update, not a copy.

## 5. Change control

For a proposed change:

1. Identify trigger and source.
2. State current baseline.
3. Describe requested outcome, not only solution.
4. Analyze benefit, impact, dependencies, risk, and alternatives.
5. Identify affected requirements, rules, data, process, UI, tests, release, training, and metrics.
6. Obtain decision from the authorized owner.
7. Update baseline, traceability, backlog, and communication.

Use:

| Change | Reason | Value | Scope impact | Data/tech impact | Time/cost evidence | Risk | Decision |
| --- | --- | --- | --- | --- | --- | --- | --- |

Do not silently absorb scope into an unrelated ticket.

## 6. RAID and decisions

Distinguish:

- Risk: uncertain future event.
- Assumption: premise treated as true pending validation.
- Issue: current problem requiring action.
- Dependency: external condition or deliverable.
- Action: assigned work.
- Decision: authoritative selection that constrains future work.

Risk fields:

- cause;
- event;
- impact;
- probability/impact or qualitative rating;
- response;
- trigger;
- owner;
- due/review date;
- residual risk.

Decision fields:

- context;
- options;
- selected option;
- rationale/evidence;
- authority;
- effective scope/date;
- consequence;
- superseded decision;
- affected artifacts.

## 7. Consistency management

When one artifact changes, check:

| Change | Likely affected artifacts |
| --- | --- |
| Scope/objective | Process, requirements, backlog, tests, outcomes |
| Business rule/status | Decision table, UI, mapping, AC/tests, reports |
| Metric | Dictionary, ETL, dashboards, export, historical data |
| Source field/schema | Mapping, transformations, tests, monitoring |
| UI action/navigation | Use case, story, training, support |
| Role/permission | Stakeholders, CRUD, UI, security, tests |
| Release scope | Migration, training, monitoring, communication |

Run a context-guardian review: conflict, stale reference, duplicate truth, missing downstream update, orphan item, and unresolved decision.

## 8. Audit checklist

- Is there one current authoritative version?
- Are approval and effective scope explicit?
- Are IDs stable and unique?
- Are facts linked to source?
- Are assumptions/open questions controlled?
- Are changes assessed and approved?
- Are all critical links traceable in both directions?
- Are superseded statements visibly retired?
- Can QA and support identify expected behavior?
- Can post-release evaluation connect results to the original need?
