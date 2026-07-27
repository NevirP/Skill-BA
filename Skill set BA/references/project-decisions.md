# Conative project decision snapshot

## Contents

1. How to use this snapshot
2. Master user journey
3. Integration principles
4. Tailor
5. ApparelMagic
6. Amazon and Loop returns
7. Magento orders
8. Manufacturing Orders
9. Product Classification
10. Replenishment custom-report issue
11. Days on site conflict
12. Delivery preferences

## 1. How to use this snapshot

This file summarizes accepted or materially relevant Conative project context known on 2026-07-27. It supports continuity; it does not replace the source artifact.

Rules:

- A newer explicitly accepted document or stakeholder decision supersedes this snapshot.
- Retrieve the named baseline before exact edits.
- If this snapshot exposes a conflict, do not resolve it silently.
- Keep proposed behavior separate from accepted current behavior.

## 2. Master user journey

The known master use-case baseline is `Conative_Master_UC (7).docx`.

The journey covers:

1. Review overall business performance.
2. Analyze sales performance by dimension.
3. Analyze product performance.
4. Identify overstock products.
5. Identify understock products.
6. Plan replenishment and create a purchase order.
7. Manage purchase orders.
8. Review shipments.
9. Manage master data.

Known module notes:

- Product Performance supports Products/Variants and report templates such as Default, Best Sellers, Stockout Risks, Overstock and New Launch when evidenced in the current UI.
- Overstock commonly qualifies active and replenishable products using an approved days-of-stock threshold.
- Understock must follow the actual entry point and UI. Do not add `Restock Now`, `Order Now` or another CTA unless the current source shows it.
- PO and Shipment details have been treated as read-only in the known master flow unless a newer requirement changes them.

## 3. Integration principles

The minimum integration scope normally assesses:

- Product/Item/Variant
- Warehouse/Location
- Inventory by SKU × Location
- Sales Order/Order Line
- Purchase Order/PO Line
- Supplier/Vendor
- Stock Movement/Receiving/Transfer
- BOM/Component

Accepted conventions:

- classify fields as Required or Optional by consuming use case;
- avoid duplicate mapping when a value can be derived reliably;
- establish Source of Truth before enabling sync when sources overlap;
- use stable IDs for Product, Variant/SKU, Warehouse and transactional records;
- normalize source statuses through an explicit mapping;
- use confirmed `updated_at` or equivalent for incremental sync;
- derive Supplier Name through Supplier ID only when the relationship exists;
- derive PO open/remaining quantity from ordered minus received only when no authoritative field/rule exists and the business accepts it.

Declarative integration target flow:

1. Select/connect a platform.
2. Obtain and validate authentication.
3. Detect enabled modules/schema.
4. Determine Conative-required fields/metrics.
5. Map source data to Conative.
6. Validate, save configuration and start sync.

For an integrated platform, reuse the base configuration plus customer overrides. For a new platform, discover and validate the actual schema, then save a reusable baseline.

## 4. Tailor

Known baseline: `Tailor Fields for Conative Integration (2).docx`.

Accepted discovery:

- Tailor is a headless/customizable ERP application platform.
- Public documentation demonstrates configurable objects, GraphQL/API and workflow capabilities.
- Public examples do not prove a single standard inventory/PO/replenishment schema.
- Conative must confirm the actual schema and enabled modules for the customer application.
- Request schema relationships, enum values, sample API responses, sandbox access and authentication details.

Do not claim that Tailor lacks a standard schema. State that it was not identified in the reviewed public documentation and ask Tailor to confirm.

## 5. ApparelMagic

Known source areas include:

- Warehouse
- Item/Product
- Inventory at SKU × warehouse
- Transfer Order
- Component/Material
- BOM
- Shipment

Known source inventory fields include quantities such as inventory/on-hand, available-to-sell, allocated, open PO, in transit, open sales, picked, invoiced, received, issued, returned and required component. Use exact API evidence for field names and definitions.

Known accepted mappings:

- Add Items `Available Qty` uses the accepted `qty_inventory` source mapping.
- Shipment quantity uses the transfer line quantity (`transfer_qty`) in the accepted flow.
- Do not restore the removed `tbl_items_warehouses.qty_available` mapping without a new decision.

Known Transfer Order mapping:

| Condition | Conative status |
| --- | --- |
| `void = 1` | Cancelled |
| `is_sent = 0` and `is_received = 0` | Scheduled |
| `is_sent = 1` and `is_received = 0` | In Transit |
| `is_sent = 1` and `is_received = 1` | Delivered |

Define priority for unexpected combinations before implementation.

## 6. Amazon and Loop returns

Amazon:

- Retain `source_report` and `fulfillment_type`.
- Keep FBA and FBM logic separate.
- FBA Customer Returns supplies return-date based quantity; returned value is not assumed available from that report.
- FBM return reporting may provide return request/delivery dates, return quantity and refunded amount; verify current report schema.
- Exclude `Item Not Returned` from automatically counted returned quantity unless a newer approved business rule explicitly includes refund-only cases.

Loop:

- Keep refund quantity, exchange quantity and credit quantity distinct.
- Define any total-return metric explicitly before aggregation.

## 7. Magento orders

Known current Conative direction:

- Exclude a sale when Magento `state = canceled` or `status = canceled`.
- Other known custom statuses have historically been counted unless a specific exclusion is approved.
- Do not assume `hold` means canceled.

If changing the mapping:

- research current Magento/Adobe Commerce definitions from official documentation;
- inspect the customer's custom states/statuses;
- define precedence and historical recalculation;
- state whether hold records count toward sales.

## 8. Manufacturing Orders

Known lifecycle:

```text
Draft → Planned → In Processing → Completed
```

`Cancelled` is a separate terminal path.

Known action model:

| Status | Typical accepted actions |
| --- | --- |
| Draft | View/Edit, Confirm, Duplicate, Cancel, Delete |
| Planned | Reserve Components, Start |
| In Processing | Update Qty Completed, Complete |
| Completed | View, Duplicate |
| Cancelled | View, Duplicate |

Known quantities:

- Qty Planned
- Qty Completed
- Required Qty
- Reserved Qty
- Issued Qty
- Actual Consumed
- Variance

Known conceptual rules:

```text
Required Qty = Qty Planned × component usage / BOM yield
Variance = Issued Qty - Actual Consumed
```

Confirm units, rounding, BOM version and partial-completion behavior before implementation. Completed records are treated as effectively read-only except for duplication unless a newer design says otherwise.

## 9. Product Classification

Known baseline: `Use_Case_Product_Classification (1).docx`.

It covers Settings → Product Classification with Core Products and New Launch, including add, search and clear flows. Preserve the current UI names and accepted use-case structure when editing.

Do not infer an automatic classification rule if the current function is manual list management.

## 10. Replenishment custom-report issue

Known observed defect:

- Creating a PO from a saved Replenishment Custom Report used an older PO creation flow/data structure.
- A PO identifier could be consumed, but the record did not appear in the newer PO Management list.
- Creating the PO from the main Replenishment page worked.
- The safe known workaround was to create the PO from the main Replenishment page.

When documenting this issue, keep the scope on the Custom Report entry point and do not imply that the user missed steps.

## 11. Days on site conflict

Known agreed direction:

- Product `Days on site = Today - product.published_at`.
- For an Active product where `variant.created_at >= product.published_at`, Variant `Days on site = Today - variant.created_at`.
- For a non-Active product, Variant `Days on site = null`.

Unresolved conflict in the recorded variant rules:

- One branch says `variant.created_at < product.published_at` results in `null`.
- Another branch says an Active product with the same date condition uses `product.published_at`, which is also a timestamp rather than a day count as written.

Before implementation, resolve:

1. whether Active + variant created before first product publication returns null or a duration from product publication;
2. whether the intended result is `Today - product.published_at`;
3. rule precedence;
4. timezone/day boundary;
5. republish/reactivation behavior.

Known scope:

- Shopify brands;
- Product Performance & Dashboard, Understock and Overstock;
- default columns unchanged;
- sorting and export supported.

## 12. Delivery preferences

- Write concise, natural Vietnamese for internal messages.
- Use normal text, not stylized Unicode fonts.
- Do not add UI actions or labels not present in the source.
- For tickets, keep Context focused on the business/integration need; place detailed field mapping in a separate mapping artifact when appropriate.
- For a full Senior BA analysis, cover business problem, role, workflow, data source, metric logic, validation, edge cases, downstream impact, acceptance criteria and open questions.
