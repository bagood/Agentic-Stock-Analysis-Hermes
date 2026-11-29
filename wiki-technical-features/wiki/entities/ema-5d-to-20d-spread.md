---
type: entity
title: EMA 5D to 20D Spread
description: Definition, scale, history, lag, interpretation, and source-listed peers for EMA 5D to 20D Spread.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: ema-5d-to-20d-spread-664f6a248deb93e8
  resource: ../sources/ema-5d-to-20d-spread-664f6a248deb93e8.md
  title: EMA 5D to 20D Spread — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: EMA 5D to 20D Spread
family: Moving-average distance and spread
semantic_contract:
  meaning: (EMA5-EMA20)/EMA20
  unit_scale: decimal ratio
  lookback_sessions: 5/20 EMA; recursive history
  publication_lag_sessions: 0
---

# EMA 5D to 20D Spread

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `EMA 5D to 20D Spread`. Family: [Moving-average distance and spread](../concepts/moving-average-distance-and-spread.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^ema-5d-to-20d-spread-664f6a248deb93e8]

(EMA5-EMA20)/EMA20[^technical-feature-catalog-v1-1d2320657b931c88][^ema-5d-to-20d-spread-664f6a248deb93e8]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^ema-5d-to-20d-spread-664f6a248deb93e8] |
| History / parameters | 5/20 EMA; recursive history[^technical-feature-catalog-v1-1d2320657b931c88][^ema-5d-to-20d-spread-664f6a248deb93e8] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^ema-5d-to-20d-spread-664f6a248deb93e8] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^ema-5d-to-20d-spread-664f6a248deb93e8]
- Use the stated EMA and denominator. Close-to-EMA distance and fast-to-slow EMA spread measure different comparisons.[^ema-5d-to-20d-spread-664f6a248deb93e8]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^ema-5d-to-20d-spread-664f6a248deb93e8]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^ema-5d-to-20d-spread-664f6a248deb93e8]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^ema-5d-to-20d-spread-664f6a248deb93e8]

- [EMA 10D to 50D Spread](ema-10d-to-50d-spread.md) — source-listed peer.[^ema-5d-to-20d-spread-664f6a248deb93e8]
- [Close to EMA 5D](close-to-ema-5d.md) — source-listed peer.[^ema-5d-to-20d-spread-664f6a248deb93e8]
- [Close to EMA 20D](close-to-ema-20d.md) — source-listed peer.[^ema-5d-to-20d-spread-664f6a248deb93e8]
- [Close to EMA 50D](close-to-ema-50d.md) — source-listed peer.[^ema-5d-to-20d-spread-664f6a248deb93e8]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^ema-5d-to-20d-spread-664f6a248deb93e8]: [EMA 5D to 20D Spread — source card](../sources/ema-5d-to-20d-spread-664f6a248deb93e8.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

