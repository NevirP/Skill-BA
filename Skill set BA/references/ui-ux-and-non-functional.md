# UI, UX, and non-functional requirements

## Contents

1. UI analysis contract
2. Screen and interaction states
3. Wireframe specification
4. Usability and accessibility
5. Non-functional requirement model
6. Security and privacy
7. Operability and resilience
8. Review checklist

## 1. UI analysis contract

For each surface define:

- actor, task, and decision;
- entry point and navigation evidence;
- information hierarchy;
- default state;
- action and system response;
- field/metric definitions;
- editable/read-only/derived behavior;
- validation;
- loading, empty, error, stale, partial, and offline states;
- permissions;
- filter/search/sort/pagination;
- export/save/share;
- responsive/accessibility;
- analytics/audit.

Do not infer a control from a mockup if its behavior is not defined.

## 2. Screen and interaction states

Use a state table:

| State | Trigger | Display | Available action | System behavior | Recovery |
| --- | --- | --- | --- | --- | --- |

Cover when relevant:

- first use/onboarding;
- default with data;
- loading/skeleton;
- empty because no records;
- no search/filter result;
- partial data;
- stale data;
- validation failure;
- authorization failure;
- upstream/server failure;
- read-only/locked;
- success/confirmation;
- destructive-action confirmation/undo;
- concurrent edit/conflict.

Error requirements should state cause category, user-safe message intent, preserved input, retry/recovery, and logging/correlation needs.

## 3. Wireframe specification

If no design tool is required, create a component specification:

| Region/component | Purpose | Content/data | Interaction | State/validation | Permission | Source |
| --- | --- | --- | --- | --- | --- | --- |

Add:

- screen flow;
- component hierarchy;
- data examples;
- labels only when confirmed or clearly proposed;
- desktop/mobile behavior;
- open design decisions.

Label wireframes low fidelity. Do not present visual suggestions as approved UI requirements.

## 4. Usability and accessibility

Usability:

- match user terminology and task order;
- make system status visible;
- prevent high-impact error;
- support recovery and reversibility;
- minimize repeated entry and memory burden;
- provide sensible defaults without hiding scope;
- keep destructive and non-destructive actions distinguishable;
- use progressive disclosure for complexity.

Accessibility:

- target WCAG 2.2 level only when project policy requires it; recommend AA as a common target, not an assumed obligation;
- keyboard operability and logical focus;
- programmatic name/role/state;
- visible focus;
- text alternatives;
- color not the only cue;
- contrast and zoom/reflow;
- error identification/instruction;
- accessible tables/charts;
- touch target and timing behavior;
- authentication and repeated-entry considerations.

Engage design/accessibility specialists for formal conformance.

## 5. Non-functional requirement model

Write a measurable scenario:

```text
Under [operating condition],
when [stimulus],
the system must [response]
within/at [measure],
measured at [boundary/environment].
```

Categories:

| Category | Questions |
| --- | --- |
| Performance | Which action, load, percentile, response time, dataset size? |
| Scalability | Which dimension grows and to what target? |
| Availability | Service window, SLO, exclusions, dependency? |
| Reliability | Failure rate, data loss, consistency, recovery? |
| Security | Identity, authorization, confidentiality, integrity, abuse? |
| Privacy | Purpose, minimization, rights, retention, transfer? |
| Accessibility | Standard/version/level/scope? |
| Usability | Task success, time, error, learnability? |
| Compatibility | Browser/device/API/version? |
| Maintainability | Configurability, diagnosis, change isolation? |
| Observability | Logs, metrics, traces, alert, owner? |
| Localization | Locale, timezone, language, currency, format? |
| Portability | Import/export/migration/environment? |

Avoid “fast,” “real-time,” “secure,” “scalable,” or “user-friendly” without measure and scope.

## 6. Security and privacy

BA security analysis must elicit business and user outcomes, then involve specialists.

Security:

- actors, identities, roles, least privilege;
- authentication/session;
- object- and function-level authorization;
- sensitive fields and masking;
- data integrity and audit;
- rate/resource abuse;
- input/file validation;
- secret/credential handling;
- third-party/API trust;
- incident detection and response.

Privacy:

- purpose and lawful/approved basis;
- data subject and data category;
- collection and minimization;
- usage and sharing;
- retention/deletion;
- access/correction/export/objection rights where applicable;
- consent/notice where applicable;
- cross-border/vendor processing;
- breach/incident responsibilities;
- privacy-by-design review.

Do not provide a legal conclusion unless an authorized legal source or reviewer confirms it.

## 7. Operability and resilience

Define:

- health signal and owner;
- audit event and retention;
- error correlation;
- retry/idempotency;
- degradation/fallback;
- backup/restore and recovery objectives when in scope;
- dependency outage behavior;
- maintenance window;
- support runbook and escalation;
- feature flag/kill switch;
- rollback and data correction.

For data products, add freshness, completeness, reconciliation, and drift alerts.

## 8. Review checklist

- Does every control support a user task?
- Are all material UI states defined?
- Are labels and actions evidenced or marked proposed?
- Are error and recovery behaviors testable?
- Are NFRs measurable and scoped?
- Are role and object authorization considered?
- Are sensitive data, retention, and audit addressed?
- Are accessibility requirements appropriate to project scope?
- Are monitoring, support, and degraded behavior defined?
