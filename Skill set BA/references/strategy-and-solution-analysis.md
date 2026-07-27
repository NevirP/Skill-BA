# Strategy and solution analysis

## Contents

1. Problem and opportunity framing
2. Current-state analysis
3. Future-state design
4. Root cause and gap analysis
5. Option assessment and business case
6. Change strategy
7. Outcome and benefit model
8. Review checklist

## 1. Problem and opportunity framing

Write a neutral problem statement:

> [Actor/business area] experiences [observable problem] in [context], evidenced by [fact/baseline], causing [impact]. A successful change would improve [measurable outcome] without [critical constraint violation].

Separate:

- symptom from root cause;
- need from requested feature;
- current fact from stakeholder perception;
- business outcome from output;
- constraint from preference.

Use 5 Whys, fishbone, Pareto, causal mapping, or data analysis only when evidence supports the relationship. Do not present correlation as causation.

## 2. Current-state analysis

Capture:

- customer/user segments and jobs;
- processes, decisions, handoffs, queues, and workarounds;
- systems, data, interfaces, and source ownership;
- policies, rules, controls, and permissions;
- capacity, time, error, cost, quality, and risk baselines;
- pain points and their evidence;
- constraints and change readiness.

For each pain point:

| Pain point | Evidence | Frequency/volume | Impact | Root cause confidence | Owner |
| --- | --- | --- | --- | --- | --- |

Do not describe only the UI when the problem is operational or data-related.

## 3. Future-state design

Define:

- target customer and business outcome;
- target capability and process;
- future roles and decision rights;
- target data/system behavior;
- control, audit, support, and exception handling;
- migration/interim state;
- success measure and guardrail.

Separate:

- minimum viable target;
- later enhancement;
- non-goal;
- transition-only requirement.

State what intentionally remains manual or unchanged.

## 4. Root cause and gap analysis

Use:

| Current capability/state | Target capability/state | Gap | Cause | Requirement/change | Priority | Dependency | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |

Classify gaps:

- people/skills;
- process/policy;
- information/data;
- application/technology;
- integration;
- governance/control;
- organization/ownership.

Avoid converting every gap into software. Some require process, policy, training, or ownership change.

## 5. Option assessment and business case

Identify at least:

- do nothing/retain current state;
- improve process/configuration;
- build;
- buy/adopt external capability;
- integrate/reuse;
- limited experiment or phased option.

Compare:

| Criterion | Weight | Option A | Option B | Option C | Evidence/uncertainty |
| --- | ---: | ---: | ---: | ---: | --- |
| Strategic alignment |  |  |  |  |  |
| Customer/business value |  |  |  |  |  |
| Feasibility |  |  |  |  |  |
| Time to value |  |  |  |  |  |
| Cost/TCO |  |  |  |  |  |
| Risk/compliance |  |  |  |  |  |
| Data/integration fit |  |  |  |  |  |
| Operability/scalability |  |  |  |  |  |
| Reversibility |  |  |  |  |  |

Make scoring assumptions visible. A weighted score informs a decision; it does not replace judgment.

For a business case, define:

- baseline and affected population;
- benefits: revenue, avoided loss, cost, time, quality, compliance, learning;
- one-time and recurring cost categories;
- timing and dependency;
- quantified assumptions and confidence;
- risks and sensitivity;
- owner and measurement plan.

Do not fabricate ROI inputs.

## 6. Change strategy

Assess:

- stakeholder readiness and resistance;
- process and role change;
- data migration/backfill;
- technical sequence and dependencies;
- pilot/brand/location scope;
- training and support;
- communication;
- operational cutover;
- monitoring and rollback.

Choose phased, parallel, pilot, or big-bang only after analyzing risk and reversibility.

## 7. Outcome and benefit model

Use a results chain:

```text
Input → Capability/Output → Behavior/Adoption → Business Outcome → Strategic Value
```

For each outcome:

| Outcome | Baseline | Target | Metric definition | Data source | Cadence | Owner | Guardrail |
| --- | --- | --- | --- | --- | --- | --- | --- |

Distinguish:

- leading indicators: early behavior or adoption;
- lagging indicators: realized business result;
- guardrails: outcomes that must not deteriorate.

## 8. Review checklist

- Is the problem evidenced and solution-neutral?
- Are current and future states separately modeled?
- Are root causes labeled by confidence?
- Are non-software options considered?
- Are assumptions in benefit/cost estimates visible?
- Does the preferred option explain trade-offs and rejected alternatives?
- Are transition, adoption, support, and rollback covered?
- Can the intended value be measured after release?
