# Data analysis and business intelligence

## Contents

1. Start with the decision
2. KPI and metric architecture
3. Data discovery and profiling
4. Analytical methods
5. Dashboard and reporting requirements
6. Experiments and causal caution
7. Insight communication
8. Validation and governance

## 1. Start with the decision

Define:

- decision/action the analysis supports;
- decision owner and frequency;
- population and grain;
- time window;
- comparison/baseline;
- dimensions/segments;
- required freshness;
- acceptable uncertainty;
- action threshold;
- data limitations.

Do not build a dashboard around available columns without a decision model.

## 2. KPI and metric architecture

Build a KPI tree:

```text
Business outcome
├── Driver A
│   ├── Leading metric
│   └── Diagnostic metric
└── Driver B
    ├── Leading metric
    └── Guardrail
```

Classify:

- outcome KPI;
- driver/leading indicator;
- operational metric;
- diagnostic metric;
- quality/data-health metric;
- guardrail.

Each metric needs the full contract in `metrics-and-inventory.md`, even outside inventory.

Avoid:

- vanity metrics with no action;
- ratios without numerator/denominator definitions;
- mixing stocks and flows;
- double counting across joins;
- totals across incompatible currencies/units;
- comparing periods with unequal coverage;
- silently changing historical definitions.

## 3. Data discovery and profiling

For each dataset:

| Concern | Analysis |
| --- | --- |
| Grain | What does one row represent? |
| Key | Is it unique, stable, complete? |
| Relationships | Cardinality and orphan risk |
| Coverage | Time, population, channel, location |
| Completeness | Null/blank/default rates |
| Validity | Type, range, enum, format |
| Consistency | Cross-field/source agreement |
| Timeliness | Event, update, ingestion, refresh |
| Duplication | Exact/business-key duplicates |
| Lineage | Origin and transformations |
| Bias | Excluded or underrepresented groups |

Profile representative edge cases, not only averages.

For SQL or analytical logic, specify expected inputs/outputs and validation even if the BA does not implement the query.

## 4. Analytical methods

Choose by question:

| Question | Method |
| --- | --- |
| What happened? | Descriptive trend/segmentation |
| Why might it have happened? | Diagnostic drill-down/root-cause hypotheses |
| What may happen? | Forecast/predictive model with owner and confidence |
| What should we do? | Prescriptive options/constraints |
| Where is performance unusual? | Variance/anomaly analysis |
| Which segment behaves differently? | Cohort/segmentation |
| Where do users drop? | Funnel analysis |
| How long until an event? | Retention/survival approach |

State assumptions and do not overclaim.

Useful descriptive checks:

- distribution and percentiles, not only mean;
- absolute and percentage change;
- seasonality and comparable period;
- numerator/denominator movement;
- mix shift;
- cohort and channel;
- missing-data impact;
- sensitivity to outliers.

## 5. Dashboard and reporting requirements

Specify:

- target user and decision;
- KPI hierarchy and definitions;
- filters and default scope;
- time range and comparison;
- dimensions and drill path;
- chart/table choice;
- sorting, pagination, export;
- empty/partial/stale/error states;
- refresh timestamp and latency;
- thresholds and alert behavior;
- saved views/subscriptions;
- access/row-level security;
- performance and accessibility;
- reconciliation and source note.

Visual choice:

- line: trend;
- bar: category comparison;
- stacked bar/area: composition with controlled categories;
- scatter: relationship/distribution;
- histogram/box: distribution;
- table: exact values and many attributes;
- single KPI: one current value with context.

Avoid pie charts with many categories, dual axes without strong justification, and color-only encoding.

## 6. Experiments and causal caution

For an experiment define:

- hypothesis;
- unit of assignment;
- treatment/control;
- eligibility;
- primary metric and guardrails;
- baseline and minimum practical effect;
- duration and stopping rule;
- contamination/interference risk;
- segmentation plan;
- decision rule.

Do not claim causality from before/after or observational correlation without an appropriate design.

For predictive/AI output define:

- training/input contract;
- target/output and grain;
- horizon;
- refresh;
- confidence/quality;
- cold-start/fallback;
- monitoring/drift;
- override and accountability;
- fairness or harm risk when relevant.

## 7. Insight communication

Use:

1. Answer/conclusion.
2. Evidence and magnitude.
3. Business implication.
4. Uncertainty/limitation.
5. Recommended action or next test.

Distinguish fact, inference, and recommendation. Tailor detail to executive, operational, product, and technical audiences.

## 8. Validation and governance

Validate:

- hand-calculated sample;
- source reconciliation;
- aggregation consistency;
- filter/export consistency;
- refresh and cut-off;
- status and date inclusion;
- duplicate/null behavior;
- historical restatement;
- access control;
- owner and definition version.

Maintain a metric change log when a definition changes. State whether history is recomputed or segmented by definition version.
