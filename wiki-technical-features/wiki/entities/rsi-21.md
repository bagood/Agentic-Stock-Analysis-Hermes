---
type: entity
title: RSI 21
description: Definition, scale, history, lag, interpretation, and source-listed peers for RSI 21.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: rsi-21-f6f96a800d686c10
  resource: ../sources/rsi-21-f6f96a800d686c10.md
  title: RSI 21 — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: RSI 21
family: RSI
semantic_contract:
  meaning: 21-period relative strength index
  unit_scale: points 0..100
  lookback_sessions: 21; recursive smoothing
  publication_lag_sessions: 0
---

# RSI 21

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `RSI 21`. Family: [RSI](../concepts/rsi.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-21-f6f96a800d686c10]

21-period relative strength index[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-21-f6f96a800d686c10]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | points 0..100[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-21-f6f96a800d686c10] |
| History / parameters | 21; recursive smoothing[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-21-f6f96a800d686c10] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^rsi-21-f6f96a800d686c10] |

## Interpretation and limitations

- Keep RSI levels, point differences, and different lookbacks separate. Use the thresholds stated in each definition rather than substituting other RSI conventions.[^rsi-21-f6f96a800d686c10]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^rsi-21-f6f96a800d686c10]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^rsi-21-f6f96a800d686c10]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^rsi-21-f6f96a800d686c10]

- [RSI 7 Minus 21](rsi-7-minus-21.md) — source-listed peer.[^rsi-21-f6f96a800d686c10]
- [RSI Value](rsi-value.md) — source-listed peer.[^rsi-21-f6f96a800d686c10]
- [RSI Rate of Change 5](rsi-rate-of-change-5.md) — source-listed peer.[^rsi-21-f6f96a800d686c10]
- [RSI Up Trend](rsi-up-trend.md) — source-listed peer.[^rsi-21-f6f96a800d686c10]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^rsi-21-f6f96a800d686c10]: [RSI 21 — source card](../sources/rsi-21-f6f96a800d686c10.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

