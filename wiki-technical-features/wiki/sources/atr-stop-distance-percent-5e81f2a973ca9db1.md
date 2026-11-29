---
type: source
title: ATR Stop Distance Percent — source card
description: 'Reference card for ATR Stop Distance Percent: definition, scale, history, availability, and interpretation.'
source_id: atr-stop-distance-percent-5e81f2a973ca9db1
corpus: technical-features
original_path: features/atr-stop-distance-percent.md
raw_file: raw/atr-stop-distance-percent-5e81f2a973ca9db1/features/atr-stop-distance-percent.md
content_sha256: a80b750c77538bcb212f66e8b19e3bc602a346d0199b3742ad655084de4e73ff
created: '2026-11-14T01:54:34Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T01:59:03Z'
coverage:
  complete: true
  total_lines: 34
  ranges:
  - - 1
    - 34
limitations:
- The card contains interpretation context, not observed market-data values or a complete backend implementation.
entities:
- entities/atr-stop-distance-percent.md
concepts:
- concepts/atr-trailing-stop.md
sources:
- id: atr-stop-distance-percent-5e81f2a973ca9db1
  resource: ../../raw/atr-stop-distance-percent-5e81f2a973ca9db1/features/atr-stop-distance-percent.md
  title: features/atr-stop-distance-percent.md
---

# ATR Stop Distance Percent — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **ATR Stop Distance Percent**, in the **ATR trailing stop** navigation family, as: (Close - ATR stop) / Close[^atr-stop-distance-percent-5e81f2a973ca9db1]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^atr-stop-distance-percent-5e81f2a973ca9db1] |
| Historical observations / parameters | ATR(21), multiplier 3; recursive history[^atr-stop-distance-percent-5e81f2a973ca9db1] |
| Publication lag (sessions) | 0[^atr-stop-distance-percent-5e81f2a973ca9db1] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^atr-stop-distance-percent-5e81f2a973ca9db1]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^atr-stop-distance-percent-5e81f2a973ca9db1]
- Read stop-presence flags together with stop distance. A presence flag does not provide the numeric stop price.[^atr-stop-distance-percent-5e81f2a973ca9db1]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^atr-stop-distance-percent-5e81f2a973ca9db1]

## Connections

- [ATR Stop Distance Percent](../entities/atr-stop-distance-percent.md) — canonical feature documentation.
- [ATR trailing stop](../concepts/atr-trailing-stop.md) — family interpretation and related measurements.
- [ATR Bullish](atr-bullish-54f1aae3daf6babe.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^atr-stop-distance-percent-5e81f2a973ca9db1]
- [ATR Bearish](atr-bearish-c59c0d4562b580f3.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^atr-stop-distance-percent-5e81f2a973ca9db1]
- [Close](close-e483231851895bba.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^atr-stop-distance-percent-5e81f2a973ca9db1]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^atr-stop-distance-percent-5e81f2a973ca9db1]

[^atr-stop-distance-percent-5e81f2a973ca9db1]: [Original features/atr-stop-distance-percent.md](../../raw/atr-stop-distance-percent-5e81f2a973ca9db1/features/atr-stop-distance-percent.md)
<!-- END GENERATED -->

## Human notes

