# Conative domain reference

## Contents

1. Product position
2. Core actors
3. Functional landscape
4. Canonical business grains
5. External systems
6. Known accepted baselines
7. Terminology and boundary rules

## 1. Product position

Conative is a predictive analytics SaaS platform for retail and e-commerce brands. It centralizes sales, product, inventory, supplier, warehouse, purchase-order, shipment, returns, manufacturing, and marketing-related data into near-real-time dashboards and workflows.

Its practical value is to help users:

- understand business and product performance;
- identify overstock and understock;
- plan replenishment;
- create and track purchase orders;
- monitor inbound supply and inventory position;
- combine marketing and inventory signals;
- make faster, more explainable operational decisions.

Treat marketing language as positioning, not as proof that a feature or metric is implemented.

## 2. Core actors

| Actor | Primary concerns |
| --- | --- |
| Inventory Manager | Stock position, days of stock, understock, overstock, replenishment |
| Procurement Staff | Supplier, reorder quantity, PO creation and lifecycle |
| Ecommerce Manager | Product and channel performance, catalog status, launch performance |
| Merchandising Team | Assortment, product classification, sell-through, aging |
| Marketing Manager | Ad spend, clicks, conversion, product opportunity |
| Operations Team | Warehouses, transfers, shipments, receiving |
| Manufacturing User | BOM, components, manufacturing order, consumption and variance |
| Admin | Configuration, access, integrations, master data |
| BA | Business rules, scope, mapping, traceability, stakeholder alignment |
| Data/Integration Engineer | Source schema, ingestion, transformation, sync and monitoring |
| Developer | Application behavior, validation, persistence, compatibility |
| QA | Scenario coverage, data verification, regression and evidence |

Do not assign an actor without confirming that the role exists in the requested scope. When ownership is unclear, propose a RACI rather than silently selecting a person.

## 3. Functional landscape

| Area | Typical purpose |
| --- | --- |
| Dashboard | Overall performance, risks, opportunities, navigation into actions |
| Product Performance | Product/variant metrics, views, filters, sorting, export |
| Overstock | Find excess inventory and support reduction decisions |
| Understock | Find stock risk and support replenishment decisions |
| Replenishment | Review forecast, stock, on-order supply and reorder recommendation |
| Purchase Orders | Create/import, list, review and track purchase orders |
| Shipments | List and review inbound or transfer shipment information |
| Master Data | Items, warehouses, suppliers, components and BOM |
| Product Classification | Maintain core and new-launch product groups |
| Manufacturing Orders | Plan, reserve, issue, complete and audit production |
| Integrations | Connect commerce/ERP sources, map fields, sync and monitor data |

The accepted master journey currently covers:

1. Review overall business performance.
2. Analyze sales performance by dimension.
3. Analyze product performance.
4. Identify overstock products.
5. Identify understock products.
6. Plan replenishment and create a purchase order.
7. Manage purchase orders.
8. Review shipments.
9. Manage master data.

Do not imply that a dashboard action exists merely because it would make the journey convenient. Use only source-confirmed buttons and navigation.

## 4. Canonical business grains

| Grain | Meaning | Common mistake |
| --- | --- | --- |
| Product | Parent catalog item | Applying a product date or status to every variant without a rule |
| Variant | Sellable product option | Treating variant ID and SKU as interchangeable |
| SKU | Stock-keeping identifier | Assuming SKU is globally unique across every source |
| SKU × Location | Inventory balance at one location | Summing snapshots as if they were transactions |
| Order | Commercial header | Duplicating header totals across order lines |
| Order Line | One sold item within an order | Using line ID as product/variant ID |
| PO | Purchase-order header | Treating PO date and arrival date as the same |
| PO Line | One purchased item within a PO | Ignoring partial receiving |
| Stock Movement | Quantity event | Treating movement quantity as current on-hand |
| BOM | Finished-good recipe | Ignoring version, effective date, usage unit or yield |
| Component | Material/input item | Treating it as a sellable finished good by default |
| MO | Manufacturing-order header | Mixing planned, issued, consumed and completed quantities |

Always declare the grain of a table, API object, calculation, export, and report.

## 5. External systems

| System | Conative relevance | Evidence caution |
| --- | --- | --- |
| Shopify | Product, variant, sales, inventory and publication/status data | Confirm per-brand configuration and API field semantics |
| Amazon | FBA/FBM sales and returns | Separate report source and fulfillment type |
| ApparelMagic | Warehouse, items, inventory, transfer, BOM/component, shipment | Use actual field/API evidence; preserve warehouse grain |
| Loop | Returns, refunds, exchanges and credits | Do not collapse financially different outcomes without a rule |
| Tailor | Headless ERP/custom application platform | Schema can vary by application/customer; verify actual schema |
| Magento | Orders with state and status | State and status are related but not interchangeable |

For an external-platform fact that may have changed, research current official documentation and cite it. Do not substitute Adobe Commerce examples for a merchant's custom Magento configuration without qualification.

## 6. Known accepted baselines

Use the newest explicitly accepted version when it is available. Known historical baselines include:

| Area | Baseline |
| --- | --- |
| Master user journey | `Conative_Master_UC (7).docx` |
| Tailor minimum integration fields | `Tailor Fields for Conative Integration (2).docx` |
| Product Classification | `Use_Case_Product_Classification (1).docx` |
| Product analytics metric dictionary | `Conative_Product_Analytics_Data_Dictionary_v1.xlsx` |

These filenames are navigation hints, not permission to guess their contents. Retrieve and read the current file before exact editing or comparison.

## 7. Terminology and boundary rules

- Use `product`, `variant`, `SKU`, and `item` only according to the source and declared grain.
- Use `Stock` only after stating whether it means on hand, available, or another approved balance.
- Use `On Order` for open inbound purchase supply only when its status and quantity treatment are defined.
- Keep `Demand Forecast` as an AI-provided output unless the responsible model team has supplied the formula.
- Distinguish `Reorder Quantity`, `Replenishment Date`, `Next Arrival Date`, and `Next Arrival Quantity`; each has different dependencies.
- Distinguish `Gross Sales`, `Net Sales`, returned value, refund value, and return quantity.
- Define whether dates are event timestamps, business dates, or date-only display values.
- Define active/inactive, canceled/closed/completed, and hold semantics at the Conative mapping layer.
- Keep operational workflow separate from data-ingestion workflow.
- Do not mix current UI behavior, desired behavior, and long-term roadmap in the same requirement statement.
