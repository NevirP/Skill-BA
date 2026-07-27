# Research and discovery

## Contents

1. Research question
2. Source hierarchy
3. Evidence extraction
4. Platform capability versus customer reality
5. Discovery workshop
6. Gap analysis
7. Research output

## 1. Research question

Rewrite the request as a verifiable question before searching.

Examples:

- Does the platform officially support OAuth 2.0 Client Credentials, and what are token expiry and refresh semantics?
- Which API/report fields can provide inventory at SKU × location grain?
- How does Magento define order state versus status, and how can custom status affect Conative sales inclusion?
- Does Tailor publish a standard ERP schema, or only configurable application examples?

State why the answer matters to Conative mapping or workflow.

## 2. Source hierarchy

Prefer:

1. Current official API or product documentation.
2. Official schema/specification or generated API reference.
3. Official vendor repository or sample application.
4. Customer-specific API response, sandbox or export.
5. Confirmed stakeholder decision.
6. Reputable secondary source only when primary evidence is unavailable.

For technical claims, rely on primary sources. For any fact that may have changed, browse current documentation and cite it.

Do not treat:

- a marketing page as a field-level contract;
- a code sample as proof of a universal standard schema;
- one customer's custom status as a platform default;
- search-result snippets as sufficient evidence;
- a similar product's documentation as the target product's definition.

## 3. Evidence extraction

Maintain:

| Claim | Source | Exact section/object | Evidence type | Confidence | Conative implication | Remaining gap |
| --- | --- | --- | --- | --- | --- | --- |

Use short quotations only when exact wording matters. Otherwise paraphrase faithfully and link to the source.

Separate:

- documented fact;
- observed sample;
- inference;
- recommendation;
- question to vendor/customer.

If the documentation does not state something, write “not found in the reviewed official documentation,” not “unsupported” or “does not exist.”

## 4. Platform capability versus customer reality

Confirm all three layers:

| Layer | Question |
| --- | --- |
| Platform capability | Can the platform model or expose this data? |
| Customer configuration | Does this tenant/app use the module and fields? |
| Integration access | Can Conative retrieve it with the available scopes/endpoints? |

Only the third layer proves integration feasibility for the actual customer.

For a configurable/headless platform, request:

- actual customer schema;
- enabled modules;
- entity relationships;
- enum values;
- required/custom fields;
- sample records and edge cases;
- API/GraphQL introspection or schema export;
- sandbox access;
- authentication details;
- rate limits, pagination and webhook behavior.

## 5. Discovery workshop

Suggested agenda:

1. Business outcome and priority use cases.
2. Users and operational decisions.
3. Current process and pain points.
4. Systems and ownership.
5. Data entities, grain and history.
6. Metrics and source of truth.
7. Exceptions and manual workarounds.
8. Security/access.
9. Non-functional expectations.
10. Decisions, owners and next steps.

Ask for concrete examples:

- one normal record;
- one canceled/closed record;
- one partial receipt;
- one multi-location SKU;
- one missing/unknown field;
- one corrected historical record.

## 6. Gap analysis

Use:

| Conative need | Vendor capability evidence | Actual customer evidence | Gap | Workaround | Owner/next action |
| --- | --- | --- | --- | --- | --- |

Classify:

- available as standard;
- available through configuration;
- available through custom field/module;
- derivable;
- unavailable in reviewed evidence;
- pending customer/vendor confirmation.

Do not promote “derivable” to “available” without documenting the formula and quality risk.

## 7. Research output

Lead with:

1. direct answer;
2. evidence;
3. implication for Conative;
4. remaining questions;
5. recommended next action.

Keep internal summaries short. For vendor emails, show that research was performed without sounding adversarial:

- state what was found;
- identify what remains customer-specific or undocumented;
- ask for the exact artifact or confirmation needed;
- explain how it unblocks integration.
