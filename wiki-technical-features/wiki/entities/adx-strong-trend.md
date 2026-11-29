---
type: entity
title: ADX Strong Trend
description: Definition, scale, history, lag, interpretation, and source-listed peers for ADX Strong Trend.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: adx-strong-trend-d8897d6d94da8f0c
  resource: ../sources/adx-strong-trend-d8897d6d94da8f0c.md
  title: ADX Strong Trend — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: ADX Strong Trend
family: Directional movement and ADX
semantic_contract:
  meaning: 1 when ADX Value >= 25; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: 14 trading observation(s)
  publication_lag_sessions: 0
---

# ADX Strong Trend

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `ADX Strong Trend`. Family: [Directional movement and ADX](../concepts/directional-movement-and-adx.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^adx-strong-trend-d8897d6d94da8f0c]

1 when ADX Value >= 25; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^adx-strong-trend-d8897d6d94da8f0c]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^adx-strong-trend-d8897d6d94da8f0c] |
| History / parameters | 14 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^adx-strong-trend-d8897d6d94da8f0c] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^adx-strong-trend-d8897d6d94da8f0c] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^adx-strong-trend-d8897d6d94da8f0c]
- Separate directional balance (Plus versus Minus Directional Index) from trend strength (ADX/ADXR). Strength alone does not specify a rising or falling price trend.[^adx-strong-trend-d8897d6d94da8f0c]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^adx-strong-trend-d8897d6d94da8f0c]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^adx-strong-trend-d8897d6d94da8f0c]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^adx-strong-trend-d8897d6d94da8f0c]

- [ADX Value](adx-value.md) — source-listed peer.[^adx-strong-trend-d8897d6d94da8f0c]
- [Positive Direction](positive-direction.md) — source-listed peer.[^adx-strong-trend-d8897d6d94da8f0c]
- [ADX Change 5D](adx-change-5d.md) — source-listed peer.[^adx-strong-trend-d8897d6d94da8f0c]
- [Plus Directional Index](plus-directional-index.md) — source-listed peer.[^adx-strong-trend-d8897d6d94da8f0c]

### Explicitly named formula inputs

- [ADX Value](adx-value.md) — named in the definition.[^adx-strong-trend-d8897d6d94da8f0c]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^adx-strong-trend-d8897d6d94da8f0c]: [ADX Strong Trend — source card](../sources/adx-strong-trend-d8897d6d94da8f0c.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

