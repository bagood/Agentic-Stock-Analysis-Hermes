---
type: entity
title: Plus Directional Index
description: Definition, scale, history, lag, interpretation, and source-listed peers for Plus Directional Index.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: plus-directional-index-246752faebab2719
  resource: ../sources/plus-directional-index-246752faebab2719.md
  title: Plus Directional Index — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Plus Directional Index
family: Directional movement and ADX
semantic_contract:
  meaning: Positive directional movement index
  unit_scale: index points
  lookback_sessions: 14; recursive smoothing (ADXR also prior ADX)
  publication_lag_sessions: 0
---

# Plus Directional Index

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Plus Directional Index`. Family: [Directional movement and ADX](../concepts/directional-movement-and-adx.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^plus-directional-index-246752faebab2719]

Positive directional movement index[^technical-feature-catalog-v1-1d2320657b931c88][^plus-directional-index-246752faebab2719]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | index points[^technical-feature-catalog-v1-1d2320657b931c88][^plus-directional-index-246752faebab2719] |
| History / parameters | 14; recursive smoothing (ADXR also prior ADX)[^technical-feature-catalog-v1-1d2320657b931c88][^plus-directional-index-246752faebab2719] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^plus-directional-index-246752faebab2719] |

## Interpretation and limitations

- Separate directional balance (Plus versus Minus Directional Index) from trend strength (ADX/ADXR). Strength alone does not specify a rising or falling price trend.[^plus-directional-index-246752faebab2719]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^plus-directional-index-246752faebab2719]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^plus-directional-index-246752faebab2719]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^plus-directional-index-246752faebab2719]

- [Directional Index Spread](directional-index-spread.md) — source-listed peer.[^plus-directional-index-246752faebab2719]
- [Minus Directional Index](minus-directional-index.md) — source-listed peer.[^plus-directional-index-246752faebab2719]
- [ADX Strong Trend](adx-strong-trend.md) — source-listed peer.[^plus-directional-index-246752faebab2719]
- [Positive Direction](positive-direction.md) — source-listed peer.[^plus-directional-index-246752faebab2719]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^plus-directional-index-246752faebab2719]: [Plus Directional Index — source card](../sources/plus-directional-index-246752faebab2719.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

