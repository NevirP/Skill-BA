# Quality gates

Use these gates before finalizing a material Senior BA deliverable.

## Contents

1. Evidence
2. Business completeness
3. Logic
4. Data
5. Product behavior
6. Quality, security, and operability
7. Testing and impact
8. Governance and traceability
9. Adoption and value
10. Communication
11. Final disposition

## Gate 1 — Evidence

- Every business fact has a source or is labeled.
- The newest accepted baseline is used.
- External facts that may have changed are verified in current official sources.
- Screenshots/examples are not generalized beyond their evidence.
- No invented UI, field, formula, status, permission or workflow.
- Analyst recommendations are not written as approved decisions.
- Requests to finalize do not override unresolved business authority.

## Gate 2 — Business completeness

- Problem, actor, trigger, decision and outcome are clear.
- Baseline, target, value, and guardrail are measurable when the artifact is strategic.
- Scope and out of scope are separated.
- Current and target behavior are separated.
- Dependencies, assumptions and open questions are visible.
- The requirement supports an operational or analytical decision.
- Non-software options are considered when the request is solution-first.

## Gate 3 — Logic

- Each requirement is necessary, singular, unambiguous, feasible, and verifiable at the appropriate level.
- Decision-table branches do not overlap unless priority is defined.
- All expected branches are covered.
- Dates return the correct value type and unit.
- Null, zero, negative and future-value behavior is defined.
- State transitions and available actions are consistent.
- Derived values name every input and source.
- Timezone, date boundary, future timestamp, null order, rounding, history, retry, and fallback are not silently defaulted.

## Gate 4 — Data

- Grain and stable keys are declared.
- Source of truth is selected.
- Required/optional classification is justified by use case.
- Transformation, enum mapping and null behavior are defined.
- Refresh, incremental cursor, backfill and deletion are covered.
- Reconciliation and tolerance are testable.

## Gate 5 — Product behavior

- Each user action has a system response.
- Entry and endpoint are clear.
- Loading, empty, invalid, partial and failure states are handled where relevant.
- Sort, filter, export, saved reports and default columns are assessed.
- Permissions and audit behavior are stated only when evidenced.

## Gate 6 — Quality, security, and operability

- Relevant NFRs use measurable scenarios and operating conditions.
- Performance scope and percentile/load are defined where required.
- Identity, role, object-level authorization, sensitive data, and audit are assessed.
- Privacy purpose, minimization, retention, deletion, and sharing are assessed where personal data exists.
- Accessibility target and scope are explicit when required.
- Logging, monitoring, alert ownership, degraded behavior, recovery, and support are considered.
- Legal/security/accessibility conclusions are referred to authorized specialists where required.

## Gate 7 — Testing and impact

- Every requirement/rule maps to acceptance criteria.
- Happy path, branches, boundary and regression are covered.
- UI, backend, ETL, integration, report and historical-data impact are assessed.
- Rollout, backfill, monitoring and rollback are considered.

## Gate 8 — Governance and traceability

- Stable IDs and authoritative artifacts are identified.
- Requirement source, owner, priority, status, and version are controlled.
- Forward and backward traceability is sufficient for scope, change, test, and value.
- Decisions and accepted limitations are recorded.
- Changed content triggers review of affected process, mapping, backlog, tests, training, and metrics.
- Superseded content is visibly retired.

## Gate 9 — Adoption and value

- UAT covers realistic end-to-end business outcomes.
- Training, communication, support, and operational handoff are appropriate to the change.
- Adoption and outcome measures have baseline, target, source, cadence, and owner.
- Post-release review can distinguish delivery, usage, and realized value.
- Unintended consequences and guardrails are monitored.

## Gate 10 — Communication

- Conclusion or requested decision appears first.
- Wording matches the target audience.
- The document is concise without omitting implementation-critical detail.
- Terms are consistent.
- Open questions are specific and assigned where possible.

## Final disposition

Use one:

- **Ready** — no material blocker.
- **Ready with assumptions** — assumptions are visible and low risk.
- **Needs decision** — specific business decision blocks implementation.
- **Needs data evidence** — schema, sample or source-of-truth evidence is missing.
- **Conflicting requirements** — sources/rules must be reconciled.
- **Not ready for release** — acceptance, operational, migration, or rollback evidence is insufficient.
- **Value not demonstrated** — behavior may be delivered but outcome/adoption evidence is missing.

Never mark a deliverable Ready solely because its sections are complete.
Never mark it Ready when a material recommendation has not been approved by its decision owner.
