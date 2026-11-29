---
type: entity
title: ATR Stop Distance Percent
description: Definition, scale, history, lag, interpretation, and source-listed peers for ATR Stop Distance Percent.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: atr-stop-distance-percent-5e81f2a973ca9db1
  resource: ../sources/atr-stop-distance-percent-5e81f2a973ca9db1.md
  title: ATR Stop Distance Percent — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: ATR Stop Distance Percent
family: ATR trailing stop
semantic_contract:
  meaning: (Close - ATR stop) / Close
  unit_scale: decimal ratio
  lookback_sessions: ATR(21), multiplier 3; recursive history
  publication_lag_sessions: 0
---

# ATR Stop Distance Percent

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `ATR Stop Distance Percent`. Family: [ATR trailing stop](../concepts/atr-trailing-stop.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^atr-stop-distance-percent-5e81f2a973ca9db1]

(Close - ATR stop) / Close[^technical-feature-catalog-v1-1d2320657b931c88][^atr-stop-distance-percent-5e81f2a973ca9db1]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^atr-stop-distance-percent-5e81f2a973ca9db1] |
| History / parameters | ATR(21), multiplier 3; recursive history[^technical-feature-catalog-v1-1d2320657b931c88][^atr-stop-distance-percent-5e81f2a973ca9db1] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^atr-stop-distance-percent-5e81f2a973ca9db1] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^atr-stop-distance-percent-5e81f2a973ca9db1]
- Read stop-presence flags together with stop distance. A presence flag does not provide the numeric stop price.[^atr-stop-distance-percent-5e81f2a973ca9db1]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^atr-stop-distance-percent-5e81f2a973ca9db1]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^atr-stop-distance-percent-5e81f2a973ca9db1]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^atr-stop-distance-percent-5e81f2a973ca9db1]

- [ATR Bullish](atr-bullish.md) — source-listed peer.[^atr-stop-distance-percent-5e81f2a973ca9db1]
- [ATR Bearish](atr-bearish.md) — source-listed peer.[^atr-stop-distance-percent-5e81f2a973ca9db1]
- [Close](close.md) — source-listed peer.[^atr-stop-distance-percent-5e81f2a973ca9db1]

### Explicitly named formula inputs

- [Close](close.md) — named in the definition.[^atr-stop-distance-percent-5e81f2a973ca9db1]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^atr-stop-distance-percent-5e81f2a973ca9db1]: [ATR Stop Distance Percent — source card](../sources/atr-stop-distance-percent-5e81f2a973ca9db1.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

