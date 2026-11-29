---
type: entity
title: RSI Rate of Change 10
description: Definition, scale, history, lag, interpretation, and source-listed peers for RSI Rate of Change 10.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: rsi-rate-of-change-10-144a726ca5c253d9
  resource: ../sources/rsi-rate-of-change-10-144a726ca5c253d9.md
  title: RSI Rate of Change 10 — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: RSI Rate of Change 10
family: RSI
semantic_contract:
  meaning: RSI(t) - RSI(t-10); not percentage change
  unit_scale: RSI points
  lookback_sessions: RSI(14) plus 10-row difference
  publication_lag_sessions: 0
---

# RSI Rate of Change 10

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `RSI Rate of Change 10`. Family: [RSI](../concepts/rsi.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-rate-of-change-10-144a726ca5c253d9]

RSI(t) - RSI(t-10); not percentage change[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-rate-of-change-10-144a726ca5c253d9]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | RSI points[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-rate-of-change-10-144a726ca5c253d9] |
| History / parameters | RSI(14) plus 10-row difference[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-rate-of-change-10-144a726ca5c253d9] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-rate-of-change-10-144a726ca5c253d9] |

## Interpretation and limitations

- Read 5 as a five-point RSI difference, not a 5% return or percentage change.[^rsi-rate-of-change-10-144a726ca5c253d9]
- Keep RSI levels, point differences, and different lookbacks separate. Use the thresholds stated in each definition rather than substituting other RSI conventions.[^rsi-rate-of-change-10-144a726ca5c253d9]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^rsi-rate-of-change-10-144a726ca5c253d9]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^rsi-rate-of-change-10-144a726ca5c253d9]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^rsi-rate-of-change-10-144a726ca5c253d9]

- [RSI Value](rsi-value.md) — source-listed peer.[^rsi-rate-of-change-10-144a726ca5c253d9]
- [RSI Rate of Change 5](rsi-rate-of-change-5.md) — source-listed peer.[^rsi-rate-of-change-10-144a726ca5c253d9]
- [RSI 21](rsi-21.md) — source-listed peer.[^rsi-rate-of-change-10-144a726ca5c253d9]
- [RSI 7 Minus 21](rsi-7-minus-21.md) — source-listed peer.[^rsi-rate-of-change-10-144a726ca5c253d9]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^rsi-rate-of-change-10-144a726ca5c253d9]: [RSI Rate of Change 10 — source card](../sources/rsi-rate-of-change-10-144a726ca5c253d9.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

