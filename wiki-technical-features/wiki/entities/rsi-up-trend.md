---
type: entity
title: RSI Up Trend
description: Definition, scale, history, lag, interpretation, and source-listed peers for RSI Up Trend.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: rsi-up-trend-a1c5a089b82836de
  resource: ../sources/rsi-up-trend-a1c5a089b82836de.md
  title: RSI Up Trend — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: RSI Up Trend
family: RSI
semantic_contract:
  meaning: 1 when RSI >= 65; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: 14 trading observation(s)
  publication_lag_sessions: 0
---

# RSI Up Trend

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `RSI Up Trend`. Family: [RSI](../concepts/rsi.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-up-trend-a1c5a089b82836de]

1 when RSI >= 65; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-up-trend-a1c5a089b82836de]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-up-trend-a1c5a089b82836de] |
| History / parameters | 14 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-up-trend-a1c5a089b82836de] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-up-trend-a1c5a089b82836de] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^rsi-up-trend-a1c5a089b82836de]
- Keep RSI levels, point differences, and different lookbacks separate. Use the thresholds stated in each definition rather than substituting other RSI conventions.[^rsi-up-trend-a1c5a089b82836de]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^rsi-up-trend-a1c5a089b82836de]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^rsi-up-trend-a1c5a089b82836de]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^rsi-up-trend-a1c5a089b82836de]

- [RSI Value](rsi-value.md) — source-listed peer.[^rsi-up-trend-a1c5a089b82836de]
- [RSI Down Trend](rsi-down-trend.md) — source-listed peer.[^rsi-up-trend-a1c5a089b82836de]
- [RSI 21](rsi-21.md) — source-listed peer.[^rsi-up-trend-a1c5a089b82836de]
- [RSI Rate of Change 5](rsi-rate-of-change-5.md) — source-listed peer.[^rsi-up-trend-a1c5a089b82836de]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^rsi-up-trend-a1c5a089b82836de]: [RSI Up Trend — source card](../sources/rsi-up-trend-a1c5a089b82836de.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

