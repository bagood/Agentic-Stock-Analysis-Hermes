---
type: entity
title: EMA 10D to 50D Spread
description: Definition, scale, history, lag, interpretation, and source-listed peers for EMA 10D to 50D Spread.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: ema-10d-to-50d-spread-b9ee6c1e45699dfe
  resource: ../sources/ema-10d-to-50d-spread-b9ee6c1e45699dfe.md
  title: EMA 10D to 50D Spread — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: EMA 10D to 50D Spread
family: Moving-average distance and spread
semantic_contract:
  meaning: (EMA10-EMA50)/EMA50
  unit_scale: decimal ratio
  lookback_sessions: 10/50 EMA; recursive history
  publication_lag_sessions: 0
---

# EMA 10D to 50D Spread

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `EMA 10D to 50D Spread`. Family: [Moving-average distance and spread](../concepts/moving-average-distance-and-spread.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^ema-10d-to-50d-spread-b9ee6c1e45699dfe]

(EMA10-EMA50)/EMA50[^technical-feature-catalog-v1-1d2320657b931c88][^ema-10d-to-50d-spread-b9ee6c1e45699dfe]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^ema-10d-to-50d-spread-b9ee6c1e45699dfe] |
| History / parameters | 10/50 EMA; recursive history[^technical-feature-catalog-v1-1d2320657b931c88][^ema-10d-to-50d-spread-b9ee6c1e45699dfe] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^ema-10d-to-50d-spread-b9ee6c1e45699dfe] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]
- Use the stated EMA and denominator. Close-to-EMA distance and fast-to-slow EMA spread measure different comparisons.[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]

- [Close to EMA 50D](close-to-ema-50d.md) — source-listed peer.[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]
- [EMA 5D to 20D Spread](ema-5d-to-20d-spread.md) — source-listed peer.[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]
- [Close to EMA 10D](close-to-ema-10d.md) — source-listed peer.[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]
- [Close to EMA 20D](close-to-ema-20d.md) — source-listed peer.[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]: [EMA 10D to 50D Spread — source card](../sources/ema-10d-to-50d-spread-b9ee6c1e45699dfe.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

