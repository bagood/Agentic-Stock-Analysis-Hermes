---
type: entity
title: Accumulation Distribution Line Increasing
description: Definition, scale, history, lag, interpretation, and source-listed peers for Accumulation Distribution Line Increasing.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: accumulation-distribution-line-increasin-2140706fd4e5a8de
  resource: ../sources/accumulation-distribution-line-increasin-2140706fd4e5a8de.md
  title: Accumulation Distribution Line Increasing — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Accumulation Distribution Line Increasing
family: Accumulation Distribution Line
semantic_contract:
  meaning: 1 when normalized least-squares slope of previous 5 cumulative ADL observations > 0; 0 otherwise. Generator comparisons
    can yield 0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: cumulative history plus prior 5-row slope
  publication_lag_sessions: 0
---

# Accumulation Distribution Line Increasing

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Accumulation Distribution Line Increasing`. Family: [Accumulation Distribution Line](../concepts/accumulation-distribution-line.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^accumulation-distribution-line-increasin-2140706fd4e5a8de]

1 when normalized least-squares slope of previous 5 cumulative ADL observations > 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^accumulation-distribution-line-increasin-2140706fd4e5a8de]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^accumulation-distribution-line-increasin-2140706fd4e5a8de] |
| History / parameters | cumulative history plus prior 5-row slope[^technical-feature-catalog-v1-1d2320657b931c88][^accumulation-distribution-line-increasin-2140706fd4e5a8de] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^accumulation-distribution-line-increasin-2140706fd4e5a8de] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^accumulation-distribution-line-increasin-2140706fd4e5a8de]
- Distinguish cumulative ADL slope from its normalized change. These features depend on cumulative history and are not raw money-flow amounts.[^accumulation-distribution-line-increasin-2140706fd4e5a8de]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^accumulation-distribution-line-increasin-2140706fd4e5a8de]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^accumulation-distribution-line-increasin-2140706fd4e5a8de]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^accumulation-distribution-line-increasin-2140706fd4e5a8de]

- [Accumulation Distribution Line Decreasing](accumulation-distribution-line-decreasing.md) — source-listed peer.[^accumulation-distribution-line-increasin-2140706fd4e5a8de]
- [ADL Change 5D Normalized](adl-change-5d-normalized.md) — source-listed peer.[^accumulation-distribution-line-increasin-2140706fd4e5a8de]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^accumulation-distribution-line-increasin-2140706fd4e5a8de]: [Accumulation Distribution Line Increasing — source card](../sources/accumulation-distribution-line-increasin-2140706fd4e5a8de.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

