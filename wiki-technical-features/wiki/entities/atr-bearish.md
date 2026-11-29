---
type: entity
title: ATR Bearish
description: Definition, scale, history, lag, interpretation, and source-listed peers for ATR Bearish.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: atr-bearish-c59c0d4562b580f3
  resource: ../sources/atr-bearish-c59c0d4562b580f3.md
  title: ATR Bearish — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: ATR Bearish
family: ATR trailing stop
semantic_contract:
  meaning: 1 when ATR buy-stop is present; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: ATR(21), multiplier 3; recursive history
  publication_lag_sessions: 0
---

# ATR Bearish

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `ATR Bearish`. Family: [ATR trailing stop](../concepts/atr-trailing-stop.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^atr-bearish-c59c0d4562b580f3]

1 when ATR buy-stop is present; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^atr-bearish-c59c0d4562b580f3]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^atr-bearish-c59c0d4562b580f3] |
| History / parameters | ATR(21), multiplier 3; recursive history[^technical-feature-catalog-v1-1d2320657b931c88][^atr-bearish-c59c0d4562b580f3] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^atr-bearish-c59c0d4562b580f3] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^atr-bearish-c59c0d4562b580f3]
- Read stop-presence flags together with stop distance. A presence flag does not provide the numeric stop price.[^atr-bearish-c59c0d4562b580f3]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^atr-bearish-c59c0d4562b580f3]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^atr-bearish-c59c0d4562b580f3]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^atr-bearish-c59c0d4562b580f3]

- [ATR Bullish](atr-bullish.md) — source-listed peer.[^atr-bearish-c59c0d4562b580f3]
- [ATR Stop Distance Percent](atr-stop-distance-percent.md) — source-listed peer.[^atr-bearish-c59c0d4562b580f3]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^atr-bearish-c59c0d4562b580f3]: [ATR Bearish — source card](../sources/atr-bearish-c59c0d4562b580f3.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

