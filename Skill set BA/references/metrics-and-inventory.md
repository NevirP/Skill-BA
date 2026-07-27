# Metrics and inventory rules

## Contents

1. Metric definition contract
2. Dimensions and identifiers
3. Time logic
4. Sales and returns
5. Inventory quantities
6. Forecasting and replenishment
7. Overstock and understock
8. Purchase orders and arrivals
9. Manufacturing and BOM
10. Aggregation and validation

## 1. Metric definition contract

Define each metric with:

| Attribute | Required detail |
| --- | --- |
| Name | Approved UI and business name |
| Business purpose | Decision supported |
| Definition | Plain-language meaning |
| Formula | Reproducible expression or responsible external model |
| Grain | Product, variant, SKU, SKU × location, order line, day, etc. |
| Dimensions | Allowed grouping/filtering |
| Source of truth | System, object/report and field |
| Time basis | Event date, timezone, lookback and inclusivity |
| Status inclusion | Included/excluded source and Conative statuses |
| Null/default | Missing, zero, negative and not-applicable behavior |
| Unit/format | Currency, quantity, days, percentage and precision |
| Refresh | Cadence and latency |
| Historical behavior | Recompute or apply prospectively |
| UI behavior | Sort/filter/export/default column |
| Owner/status | Confirmed, proposed or pending |

Never publish only a formula. Its grain and inclusion rules are part of the definition.

## 2. Dimensions and identifiers

Common product analytics dimensions include:

- Product Title
- Variant Title
- SKU
- Product ID
- Variant ID
- Category
- Collection
- Color
- Size
- Barcode
- Product Status
- Supplier
- Warehouse/Location
- Brand
- Channel

Identifiers support joins; titles support display. Do not use a mutable title as a key.

## 3. Time logic

For every date-based metric, specify:

- source timestamp;
- timezone used to convert to business date;
- `Today` definition and evaluation time;
- whether start/end dates are inclusive;
- floor/ceiling behavior for partial days;
- first-ever event versus latest event;
- republish/reactivate behavior;
- future timestamps;
- missing timestamps;
- historical backfill.

Example duration pattern:

```text
days = max(date(today_in_business_timezone) - date(start_timestamp_in_business_timezone), 0)
```

Use this only after the business confirms day-boundary and future-date handling.

When product and variant dates interact, build a decision table and ensure branches do not overlap. A duration metric must return a duration or null, not a raw timestamp.

## 4. Sales and returns

For sales metrics, define:

- order versus order-line grain;
- source status/state inclusion;
- order date versus processed/paid/fulfilled date;
- gross versus net value;
- discount, tax, shipping and currency conversion;
- cancellation and refund timing;
- quantity sign;
- test/fraud/internal orders;
- historical status changes.

For returns, keep these separate unless an approved metric combines them:

- return quantity;
- refunded quantity/value;
- exchange quantity/value;
- store credit quantity/value;
- item not returned/refund-only.

Do not auto-count `Item Not Returned` as returned inventory unless the business explicitly confirms the refund-only rule.

## 5. Inventory quantities

Potential quantities:

| Quantity | Typical meaning | Required confirmation |
| --- | --- | --- |
| On Hand | Physically recorded stock | Include damaged/quarantine? |
| Available / ATS | Sellable or promiseable stock | Exact subtraction/addition formula |
| Allocated | Reserved for demand | Order statuses and timing |
| On Order | Open inbound PO supply | PO status and remaining quantity |
| In Transit | Shipped but not received | Transfer versus supplier inbound |
| Backordered | Demand not currently fulfillable | Order status and allocation rule |
| Received | Receipt event quantity | Period versus lifetime |
| Required Component | Component demand from production | Planned versus released MOs |

Never assume a source field called `available` matches Conative ATS. Map from source evidence.

For a SKU-by-location source, aggregate to SKU only with an explicit location rule. Do not mix snapshots from different timestamps.

## 6. Forecasting and replenishment

For AI-provided `Demand Forecast`, specify:

- forecast horizon and grain;
- training/input data contract;
- output unit;
- refresh cadence;
- confidence or quality indicator;
- new/low-history item behavior;
- manual override and fallback;
- model owner.

Do not fabricate the algorithm.

For `Reorder Quantity`, document the approved replenishment formula and all inputs. A common conceptual form is:

```text
target demand during coverage period
+ safety stock
- available supply
- eligible on-order supply
```

This is not an approved Conative formula unless confirmed. Also define MOQ, pack size, supplier constraints, rounding, negative result, and manual edit behavior.

For `Replenishment Date`, state whether it means order-by date, stockout-risk date or recommended purchase date. Define its relationship to forecast, current stock, lead time, review period and safety buffer.

## 7. Overstock and understock

For overstock/understock qualification, specify:

- primary threshold metric;
- threshold value and inclusive/exclusive operator;
- forecast horizon;
- product status;
- replenishable flag;
- excluded products/locations;
- zero-demand and zero-stock behavior;
- AI confidence/fallback;
- evaluation grain and aggregation;
- refresh cadence.

Keep qualification logic separate from suggested action.

If an accepted baseline uses a threshold such as Days of Stock greater than a configured value, do not hard-code it elsewhere without confirming scope and configurability.

## 8. Purchase orders and arrivals

Define:

- ordered, received, canceled and remaining quantity;
- PO header versus line status;
- partial receipt;
- over-receipt;
- line cancellation;
- expected versus actual arrival;
- multiple shipments or receipts;
- supplier and warehouse;
- currency and cost.

Fallback only when approved:

```text
remaining quantity = max(ordered quantity - accepted received quantity, 0)
```

`Next Arrival Date` and `Next Arrival Quantity` must be chosen from eligible open inbound lines/shipments with an explicit ordering rule. Do not simply use the latest PO creation date.

## 9. Manufacturing and BOM

Keep distinct:

- Qty Planned
- Qty Completed
- Required Qty
- Reserved Qty
- Issued Qty
- Actual Consumed
- Variance

An accepted conceptual requirement can use:

```text
required quantity = planned finished-good quantity × component usage / BOM yield
variance = issued quantity - actual consumed quantity
```

Confirm units, yield definition, rounding, scrap, substitute components and BOM version before implementation.

For component readiness, define aggregation across lines. Mixed readiness may produce a partial state only if that state exists in the accepted status model.

## 10. Aggregation and validation

Validate metrics using:

- hand-calculated examples;
- reconciliation to the source report/API;
- distinct-key and duplicate checks;
- aggregation from line to header/product;
- multiple locations/channels;
- time-zone boundaries;
- null, zero and negative inputs;
- cancellation/refund/return;
- partial receipts;
- backfill versus new incremental data;
- sort, filter and export consistency.

Store example inputs and expected outputs with the business rule whenever the calculation is nontrivial.
