# [Source platform] → Conative integration mapping

## Scope and source of truth

| Conative entity/metric | Business use | Required/Optional | Source of truth | Consuming module |
| --- | --- | --- | --- | --- |

## Entity relationships and grain

| Entity | Grain/key | Parent | Cardinality | History behavior |
| --- | --- | --- | --- | --- |

## Source-to-target mapping

| Conative entity | Target field | Business definition | Req./Opt. | Type/format | Grain | Source object/endpoint | Source field/path | Transformation | Null/default | Enum mapping | Example | Refresh/cursor | Validation | Evidence/status | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## Status mapping

| Source state | Source status | Other condition | Conative status | Metric inclusion | Available actions | Unknown fallback |
| --- | --- | --- | --- | --- | --- | --- |

## Sync contract

| Concern | Rule |
| --- | --- |
| Initial backfill |  |
| Incremental cursor |  |
| Cadence/latency |  |
| Upsert key |  |
| Delete/cancel |  |
| Late-arriving data |  |
| Retry/idempotency |  |
| Rate limit |  |
| Monitoring |  |

## Authentication, security, and access

| Concern | Requirement/evidence | Owner/status |
| --- | --- | --- |
| Authentication flow |  |  |
| Required scopes/roles |  |  |
| Tenant/environment |  |  |
| Token expiry/rotation |  |  |
| Webhook signing/trust |  |  |
| Sensitive data/masking |  |  |
| Audit/retention |  |  |
| Rate/resource limits |  |  |

Never include secret values in this artifact.

## Validation and reconciliation

| Check | Source result | Target result | Tolerance | Status/evidence |
| --- | --- | --- | --- | --- |

## Gaps and decisions

| ID | Gap/question | Impact | Owner | Next action/status |
| --- | --- | --- | --- | --- |
