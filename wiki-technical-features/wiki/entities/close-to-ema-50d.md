---
type: entity
title: Close to EMA 50D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Close to EMA 50D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: close-to-ema-50d-22ac2d3cd6ab2883
  resource: ../sources/close-to-ema-50d-22ac2d3cd6ab2883.md
  title: Close to EMA 50D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Close to EMA 50D
family: Moving-average distance and spread
semantic_contract:
  meaning: (Close - EMA50) / EMA50
  unit_scale: decimal ratio
  lookback_sessions: EMA(50); recursive history
  publication_lag_sessions: 0
---

# Close to EMA 50D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Close to EMA 50D`. Family: [Moving-average distance and spread](../concepts/moving-average-distance-and-spread.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^close-to-ema-50d-22ac2d3cd6ab2883]

(Close - EMA50) / EMA50[^technical-feature-catalog-v1-1d2320657b931c88][^close-to-ema-50d-22ac2d3cd6ab2883]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^close-to-ema-50d-22ac2d3cd6ab2883] |
| History / parameters | EMA(50); recursive history[^technical-feature-catalog-v1-1d2320657b931c88][^close-to-ema-50d-22ac2d3cd6ab2883] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^close-to-ema-50d-22ac2d3cd6ab2883] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^close-to-ema-50d-22ac2d3cd6ab2883]
- Use the stated EMA and denominator. Close-to-EMA distance and fast-to-slow EMA spread measure different comparisons.[^close-to-ema-50d-22ac2d3cd6ab2883]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^close-to-ema-50d-22ac2d3cd6ab2883]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^close-to-ema-50d-22ac2d3cd6ab2883]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^close-to-ema-50d-22ac2d3cd6ab2883]

- [EMA 10D to 50D Spread](ema-10d-to-50d-spread.md) — source-listed peer.[^close-to-ema-50d-22ac2d3cd6ab2883]
- [Close to EMA 20D](close-to-ema-20d.md) — source-listed peer.[^close-to-ema-50d-22ac2d3cd6ab2883]
- [Close to EMA 5D](close-to-ema-5d.md) — source-listed peer.[^close-to-ema-50d-22ac2d3cd6ab2883]
- [Close to EMA 10D](close-to-ema-10d.md) — source-listed peer.[^close-to-ema-50d-22ac2d3cd6ab2883]

### Explicitly named formula inputs

- [Close](close.md) — named in the definition.[^close-to-ema-50d-22ac2d3cd6ab2883]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^close-to-ema-50d-22ac2d3cd6ab2883]: [Close to EMA 50D — source card](../sources/close-to-ema-50d-22ac2d3cd6ab2883.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

