# Solution evaluation and adoption

## Contents

1. Evaluation plan
2. UAT
3. Release readiness
4. Adoption and training
5. Performance and value evaluation
6. Limitation analysis
7. Improvement and closure

## 1. Evaluation plan

Define before release:

- original need and outcome;
- baseline/target/guardrail;
- in-scope users, processes, brands, channels, and data;
- functional and NFR acceptance;
- UAT decision owner;
- rollout and observation window;
- data sources and instrumentation;
- support/escalation;
- go/no-go and rollback criteria;
- post-release review date.

Acceptance confirms specified behavior. Evaluation determines whether the solution delivers value.

## 2. UAT

Design business-language scenarios around end-to-end outcomes:

| Scenario | Business role | Preconditions/data | Steps | Expected outcome | Requirement/AC | Evidence |
| --- | --- | --- | --- | --- | --- | --- |

Include:

- critical normal journeys;
- business-rule branches;
- exception and recovery;
- permissions;
- realistic data and volume;
- migrated/historical records;
- integration timing/failure;
- report/export/reconciliation;
- operational handoff.

Define:

- environment and data ownership;
- tester roles;
- issue severity;
- retest/regression;
- acceptance authority;
- sign-off evidence;
- treatment of accepted known limitations.

Do not use UAT as the first time business stakeholders see the target behavior.

## 3. Release readiness

Assess:

- approved requirements/AC;
- resolved material decisions;
- implementation and regression evidence;
- migration/backfill and reconciliation;
- security/privacy/accessibility review;
- performance/operability;
- monitoring and alert ownership;
- support/runbook;
- release notes;
- training and communication;
- feature flag/brand scope;
- rollback/data-correction path;
- vendor/customer coordination.

Use a verdict:

- Ready;
- Ready with accepted limitations;
- Conditional go with named actions;
- No-go.

Every exception needs owner, due date, risk acceptance authority, and contingency.

## 4. Adoption and training

Segment:

- impacted user role;
- workflow/behavior change;
- skill/knowledge gap;
- communication need;
- training format;
- support need;
- adoption measure.

Training should be task-based:

1. Context and outcome.
2. Preconditions/access.
3. Normal task.
4. Decisions and key terms.
5. Exceptions/recovery.
6. Practice exercise.
7. Help/support.

Create FAQ from real questions and failure patterns, not generic marketing content.

Possible adoption measures:

- eligible versus active users;
- feature/task completion;
- time to first value;
- repeat usage;
- manual-workaround reduction;
- error/support rate;
- completion time;
- satisfaction or confidence;
- business outcome contribution.

## 5. Performance and value evaluation

Compare:

| Outcome/metric | Baseline | Target | Actual | Period | Segment | Confidence/limitation | Decision |
| --- | ---: | ---: | ---: | --- | --- | --- | --- |

Analyze:

- solution performance against AC/NFR;
- user adoption and behavior;
- operational process change;
- data quality and reliability;
- business outcome and guardrail;
- unintended consequence;
- external factor and attribution limitation.

Do not declare value solely from delivery completion or usage volume.

## 6. Limitation analysis

Solution limitation:

- defect or quality issue;
- missing/incorrect requirement;
- design usability problem;
- data/integration constraint;
- performance/operational issue;
- training/adoption problem.

Enterprise/environment limitation:

- policy/process;
- skill/capacity;
- organization/ownership;
- legacy system/data;
- vendor/contract;
- market/regulatory context.

Recommend the correct intervention type rather than defaulting to another feature.

## 7. Improvement and closure

For each finding:

| Finding | Evidence | Root-cause hypothesis | Recommendation | Value/risk | Owner | Priority | Follow-up measure |
| --- | --- | --- | --- | --- | --- | --- | --- |

Close only when:

- acceptance and known limitations are recorded;
- measures and ownership continue after the project;
- support and documentation are operational;
- deferred items are explicitly owned;
- superseded artifacts are marked;
- lessons improve the BA approach.
