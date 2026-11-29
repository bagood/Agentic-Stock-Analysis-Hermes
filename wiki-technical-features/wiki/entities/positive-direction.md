---
type: entity
title: Positive Direction
description: Definition, scale, history, lag, interpretation, and source-listed peers for Positive Direction.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: positive-direction-0bcec9338ebe2ab8
  resource: ../sources/positive-direction-0bcec9338ebe2ab8.md
  title: Positive Direction — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Positive Direction
family: Directional movement and ADX
semantic_contract:
  meaning: 1 when Plus Directional Index > Minus Directional Index; 0 otherwise. Generator comparisons can yield 0 during
    underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: 14 trading observation(s)
  publication_lag_sessions: 0
---

# Positive Direction

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Positive Direction`. Family: [Directional movement and ADX](../concepts/directional-movement-and-adx.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^positive-direction-0bcec9338ebe2ab8]

1 when Plus Directional Index > Minus Directional Index; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^positive-direction-0bcec9338ebe2ab8]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^positive-direction-0bcec9338ebe2ab8] |
| History / parameters | 14 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^positive-direction-0bcec9338ebe2ab8] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^positive-direction-0bcec9338ebe2ab8] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^positive-direction-0bcec9338ebe2ab8]
- Separate directional balance (Plus versus Minus Directional Index) from trend strength (ADX/ADXR). Strength alone does not specify a rising or falling price trend.[^positive-direction-0bcec9338ebe2ab8]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^positive-direction-0bcec9338ebe2ab8]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^positive-direction-0bcec9338ebe2ab8]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^positive-direction-0bcec9338ebe2ab8]

- [Plus Directional Index](plus-directional-index.md) — source-listed peer.[^positive-direction-0bcec9338ebe2ab8]
- [Minus Directional Index](minus-directional-index.md) — source-listed peer.[^positive-direction-0bcec9338ebe2ab8]
- [Directional Index Spread](directional-index-spread.md) — source-listed peer.[^positive-direction-0bcec9338ebe2ab8]
- [ADX Strong Trend](adx-strong-trend.md) — source-listed peer.[^positive-direction-0bcec9338ebe2ab8]

### Explicitly named formula inputs

- [Plus Directional Index](plus-directional-index.md) — named in the definition.[^positive-direction-0bcec9338ebe2ab8]
- [Minus Directional Index](minus-directional-index.md) — named in the definition.[^positive-direction-0bcec9338ebe2ab8]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^positive-direction-0bcec9338ebe2ab8]: [Positive Direction — source card](../sources/positive-direction-0bcec9338ebe2ab8.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

