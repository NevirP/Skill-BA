# Integration and data mapping

## Contents

1. Integration discovery workflow
2. Minimum Conative entity coverage
3. Source-of-truth rules
4. Field mapping contract
5. Relationship and grain validation
6. Status normalization
7. Sync behavior
8. Authentication and access
9. Dynamic and declarative integration
10. Platform-specific cautions
11. Validation and acceptance

## 1. Integration discovery workflow

Analyze an integration in this sequence:

1. Confirm business scope and consuming Conative modules.
2. Identify the customer/brand, source platform, enabled modules and customizations.
3. Confirm access method, environment, tenant/app identifier and API version.
4. Obtain actual schema, entity relationships, enum values, sample records and API responses.
5. Establish source of truth by entity and metric.
6. Define source-to-target mapping and transformations.
7. Define full load, incremental sync, delete/cancel behavior and failure recovery.
8. Validate counts, keys, referential integrity, values and business outcomes.
9. Define monitoring, ownership, rollout and support.

Public documentation can prove platform capability. It cannot prove that a particular customer has enabled an object, module or field.

## 2. Minimum Conative entity coverage

Assess the following as applicable:

- Product / Item / Variant
- Warehouse / Location
- Inventory by SKU × Location
- Sales Order / Order Line
- Purchase Order / PO Line
- Supplier / Vendor
- Stock Movement / Receiving / Transfer
- Shipment
- Return / Refund / Exchange
- BOM / Component
- Manufacturing / Production Order
- Marketing facts when included in scope

For each entity, state:

- required or optional for the consuming use case;
- business grain;
- stable key and parent/child keys;
- timestamps and status;
- source endpoint/object;
- sample availability;
- source-of-truth owner;
- dependent Conative metrics and screens.

Do not request every available source field. Start from Conative's business requirements.

## 3. Source-of-truth rules

When Shopify, Amazon, ERP or another platform supplies overlapping data:

| Entity/metric | Candidate sources | Selected source | Reason | Fallback | Conflict rule |
| --- | --- | --- | --- | --- | --- |

Do not enable production sync until material conflicts are resolved.

Selection factors:

- operational ownership;
- completeness and historical coverage;
- update latency;
- key stability;
- business meaning;
- correction/cancellation behavior;
- customer configuration;
- auditability.

Source of truth can differ by entity. For example, catalog data may come from commerce while procurement comes from ERP.

## 4. Field mapping contract

Use one row per Conative target field:

| Column | Definition |
| --- | --- |
| Conative entity | Target entity |
| Target field | Canonical field |
| Business definition | Meaning, not only label |
| Required/Optional | Required for stated scope or optional enhancement |
| Data type/format | Type, length, timezone, precision |
| Grain | Record uniqueness |
| Source system | Platform/application |
| Source object/endpoint | Exact object, report or endpoint |
| Source field/path | Exact field or JSON/GraphQL path |
| Transformation | Formula, lookup, normalization or derivation |
| Null/default | Handling when absent |
| Enum/status mapping | Source-to-Conative values |
| Example | Representative input and output |
| Refresh/cursor | Full load or incremental logic |
| Validation | Count, uniqueness, range or reconciliation |
| Evidence/status | Confirmed, derived, assumption or open |
| Owner | Decision or data owner |

Rules:

- Prefer stable source IDs for Product, Variant/SKU, Warehouse, Order, PO and Supplier.
- Do not map a line ID into a Product/Variant/SKU ID.
- Do not duplicate a mapped value when another target field can be reliably derived.
- Derive Supplier Name from Supplier ID only if a supplier master relationship is available.
- Derive PO remaining/open quantity as `max(ordered quantity - received quantity, 0)` only when no more authoritative source rule exists and the business accepts the derivation.
- Record unit and currency conversions explicitly.
- Preserve original source identifiers for traceability.

## 5. Relationship and grain validation

Document relationship cardinality:

- Product 1:N Variant
- Variant/SKU N:M Warehouse through inventory balance
- Order 1:N Order Line
- PO 1:N PO Line
- Supplier 1:N PO when applicable
- Finished Good N:M Component through BOM
- Transfer/Shipment 1:N Line

Validate:

- uniqueness of the declared key;
- missing parent records;
- duplicate lines caused by joins;
- snapshot timestamp consistency;
- warehouse/location identity;
- SKU reuse or blank SKU;
- partial receipt and split shipment behavior;
- BOM version/effective-date behavior.

## 6. Status normalization

Create an explicit matrix:

| Source state | Source status | Other conditions | Conative status | Included in metric? | Available actions | Notes |
| --- | --- | --- | --- | --- | --- | --- |

Do not assume `state` and `status` are interchangeable. Do not group hold, canceled, closed and complete unless the business meaning is confirmed.

Define:

- precedence if both state and status exist;
- treatment of custom statuses;
- historical remapping when rules change;
- unknown status fallback;
- sales/inventory inclusion;
- transition monitoring.

## 7. Sync behavior

Specify:

- initial backfill window;
- full-load batching and pagination;
- incremental cursor, preferably confirmed `updated_at` or change token;
- cadence and acceptable latency;
- timezone and watermark semantics;
- insert/update/upsert key;
- deletion, archival, cancellation and hard-delete behavior;
- late-arriving and out-of-order updates;
- retry, idempotency and duplicate prevention;
- API rate limits and throttling;
- reconciliation frequency;
- monitoring and alert owner.

For snapshot inventory, retain a clear snapshot timestamp. Do not sum daily snapshots to calculate flow.

For event data, distinguish event time, source-updated time and ingestion time.

## 8. Authentication and access

Confirm from current vendor documentation:

- OAuth flow, API key or other method;
- client/user type;
- requested scopes;
- token endpoint and audience;
- token expiry and refresh behavior;
- sandbox and production credentials;
- tenant/application identifier;
- webhook signing;
- IP/network constraints;
- credential owner and rotation.

Never request secrets in a requirement document. Record only the secure handoff process and ownership.

## 9. Dynamic and declarative integration

For a previously integrated platform:

1. Reuse the approved base configuration and mapping.
2. Detect enabled modules and compare the customer's actual schema.
3. Add or adjust custom fields/modules.
4. Validate and save a customer-specific version.

For a new platform:

1. Identify actual schema and enabled modules.
2. Map required Conative entities and fields.
3. Validate the configuration against sample data.
4. Save a reusable platform baseline plus customer overrides.

Typical responsibility split:

| Activity | Accountable/Responsible roles |
| --- | --- |
| Business need, definition, required/optional and acceptance | BA/Product |
| Source schema and extraction feasibility | Integration/Data Engineer |
| Authentication and connectivity | Integration Engineer/Platform Admin |
| Mapping implementation and transformation | Data/Integration Engineer |
| UI/system behavior | Product/BA/Developer |
| End-to-end verification | QA with BA/Data support |
| Customer source-of-truth decision | Product/BA with customer owner |

Adjust the RACI to the actual team; this is a starting model.

## 10. Platform-specific cautions

### Tailor

Treat Tailor as a headless/customizable ERP application platform. Verify the actual schema for each customer application. Request base schema, relations, enums and sample API responses; public examples are not evidence of a unified inventory or PO schema.

### ApparelMagic

Preserve SKU-by-warehouse grain. Confirm field definitions from actual API data. For transfer orders, validate status from source flags and use line transfer quantity for shipment/transfer quantity when that mapping is accepted.

### Amazon

Separate FBA and FBM and retain source report plus fulfillment type. Do not infer returned value from a report that only supplies return quantity. Define refund-only cases explicitly.

### Loop

Keep return, refund, exchange and credit concepts distinct until the business defines aggregation.

### Magento

Map `state` and `status` explicitly, including custom statuses. Confirm how canceled and hold records affect Conative sales.

### Shopify

Confirm product versus variant fields, publication/channel semantics, inventory locations and brand-specific configuration.

## 11. Validation and acceptance

At minimum validate:

- source and target record counts by business grain;
- required-field completeness;
- key uniqueness;
- orphan relationships;
- status distribution;
- quantities and monetary totals;
- timezone/date samples;
- incremental create, update, cancel and delete;
- retry/idempotency;
- downstream dashboard/report values;
- export and saved-report behavior;
- reconciliation evidence and tolerance.

Use representative edge cases, not only a happy-path sample.
