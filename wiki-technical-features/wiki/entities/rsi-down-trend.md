---
type: entity
title: RSI Down Trend
description: Definition, scale, history, lag, interpretation, and source-listed peers for RSI Down Trend.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: rsi-down-trend-743eb4b75b660dfd
  resource: ../sources/rsi-down-trend-743eb4b75b660dfd.md
  title: RSI Down Trend — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: RSI Down Trend
family: RSI
semantic_contract:
  meaning: 1 when RSI <= 35; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: 14 trading observation(s)
  publication_lag_sessions: 0
---

# RSI Down Trend

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `RSI Down Trend`. Family: [RSI](../concepts/rsi.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-down-trend-743eb4b75b660dfd]

1 when RSI <= 35; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-down-trend-743eb4b75b660dfd]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-down-trend-743eb4b75b660dfd] |
| History / parameters | 14 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-down-trend-743eb4b75b660dfd] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-down-trend-743eb4b75b660dfd] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^rsi-down-trend-743eb4b75b660dfd]
- Keep RSI levels, point differences, and different lookbacks separate. Use the thresholds stated in each definition rather than substituting other RSI conventions.[^rsi-down-trend-743eb4b75b660dfd]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^rsi-down-trend-743eb4b75b660dfd]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^rsi-down-trend-743eb4b75b660dfd]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^rsi-down-trend-743eb4b75b660dfd]

- [RSI Value](rsi-value.md) — source-listed peer.[^rsi-down-trend-743eb4b75b660dfd]
- [RSI Up Trend](rsi-up-trend.md) — source-listed peer.[^rsi-down-trend-743eb4b75b660dfd]
- [RSI 21](rsi-21.md) — source-listed peer.[^rsi-down-trend-743eb4b75b660dfd]
- [RSI Rate of Change 5](rsi-rate-of-change-5.md) — source-listed peer.[^rsi-down-trend-743eb4b75b660dfd]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^rsi-down-trend-743eb4b75b660dfd]: [RSI Down Trend — source card](../sources/rsi-down-trend-743eb4b75b660dfd.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

