---
type: entity
title: ADX Change 5D
description: Definition, scale, history, lag, interpretation, and source-listed peers for ADX Change 5D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: adx-change-5d-8db35eb6c69eb642
  resource: ../sources/adx-change-5d-8db35eb6c69eb642.md
  title: ADX Change 5D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: ADX Change 5D
family: Directional movement and ADX
semantic_contract:
  meaning: ADX(t) - ADX(t-5)
  unit_scale: points
  lookback_sessions: ADX(14) plus 5-row difference
  publication_lag_sessions: 0
---

# ADX Change 5D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `ADX Change 5D`. Family: [Directional movement and ADX](../concepts/directional-movement-and-adx.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^adx-change-5d-8db35eb6c69eb642]

ADX(t) - ADX(t-5)[^technical-feature-catalog-v1-1d2320657b931c88][^adx-change-5d-8db35eb6c69eb642]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | points[^technical-feature-catalog-v1-1d2320657b931c88][^adx-change-5d-8db35eb6c69eb642] |
| History / parameters | ADX(14) plus 5-row difference[^technical-feature-catalog-v1-1d2320657b931c88][^adx-change-5d-8db35eb6c69eb642] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^adx-change-5d-8db35eb6c69eb642] |

## Interpretation and limitations

- Preserve point units. For subtraction or change features, the sign follows the ordering in the definition and is not a percentage return.[^adx-change-5d-8db35eb6c69eb642]
- Separate directional balance (Plus versus Minus Directional Index) from trend strength (ADX/ADXR). Strength alone does not specify a rising or falling price trend.[^adx-change-5d-8db35eb6c69eb642]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^adx-change-5d-8db35eb6c69eb642]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^adx-change-5d-8db35eb6c69eb642]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^adx-change-5d-8db35eb6c69eb642]

- [ADX Value](adx-value.md) — source-listed peer.[^adx-change-5d-8db35eb6c69eb642]
- [ADXR Value](adxr-value.md) — source-listed peer.[^adx-change-5d-8db35eb6c69eb642]
- [ADX Strong Trend](adx-strong-trend.md) — source-listed peer.[^adx-change-5d-8db35eb6c69eb642]
- [Plus Directional Index](plus-directional-index.md) — source-listed peer.[^adx-change-5d-8db35eb6c69eb642]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^adx-change-5d-8db35eb6c69eb642]: [ADX Change 5D — source card](../sources/adx-change-5d-8db35eb6c69eb642.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

