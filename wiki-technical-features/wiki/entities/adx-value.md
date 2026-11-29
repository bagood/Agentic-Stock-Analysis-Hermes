---
type: entity
title: ADX Value
description: Definition, scale, history, lag, interpretation, and source-listed peers for ADX Value.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: adx-value-06f9a3057b3cc4cf
  resource: ../sources/adx-value-06f9a3057b3cc4cf.md
  title: ADX Value — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: ADX Value
family: Directional movement and ADX
semantic_contract:
  meaning: Average directional movement strength
  unit_scale: index points
  lookback_sessions: 14; recursive smoothing (ADXR also prior ADX)
  publication_lag_sessions: 0
---

# ADX Value

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `ADX Value`. Family: [Directional movement and ADX](../concepts/directional-movement-and-adx.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^adx-value-06f9a3057b3cc4cf]

Average directional movement strength[^technical-feature-catalog-v1-1d2320657b931c88][^adx-value-06f9a3057b3cc4cf]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | index points[^technical-feature-catalog-v1-1d2320657b931c88][^adx-value-06f9a3057b3cc4cf] |
| History / parameters | 14; recursive smoothing (ADXR also prior ADX)[^technical-feature-catalog-v1-1d2320657b931c88][^adx-value-06f9a3057b3cc4cf] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^adx-value-06f9a3057b3cc4cf] |

## Interpretation and limitations

- A larger value describes stronger directional movement, not an inherently bullish direction.[^adx-value-06f9a3057b3cc4cf]
- Separate directional balance (Plus versus Minus Directional Index) from trend strength (ADX/ADXR). Strength alone does not specify a rising or falling price trend.[^adx-value-06f9a3057b3cc4cf]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^adx-value-06f9a3057b3cc4cf]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^adx-value-06f9a3057b3cc4cf]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^adx-value-06f9a3057b3cc4cf]

- [ADX Strong Trend](adx-strong-trend.md) — source-listed peer.[^adx-value-06f9a3057b3cc4cf]
- [ADX Change 5D](adx-change-5d.md) — source-listed peer.[^adx-value-06f9a3057b3cc4cf]
- [ADXR Value](adxr-value.md) — source-listed peer.[^adx-value-06f9a3057b3cc4cf]
- [Plus Directional Index](plus-directional-index.md) — source-listed peer.[^adx-value-06f9a3057b3cc4cf]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^adx-value-06f9a3057b3cc4cf]: [ADX Value — source card](../sources/adx-value-06f9a3057b3cc4cf.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

