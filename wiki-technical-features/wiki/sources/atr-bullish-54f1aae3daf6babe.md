---
type: source
title: ATR Bullish — source card
description: 'Reference card for ATR Bullish: definition, scale, history, availability, and interpretation.'
source_id: atr-bullish-54f1aae3daf6babe
corpus: technical-features
original_path: features/atr-bullish.md
raw_file: raw/atr-bullish-54f1aae3daf6babe/features/atr-bullish.md
content_sha256: 935e51ae3c4e5dd1b64a48a3ca1a2248f6b75455e1b7c894c21935ed31080de8
created: '2026-11-14T01:54:34Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T01:59:03Z'
coverage:
  complete: true
  total_lines: 33
  ranges:
  - - 1
    - 33
limitations:
- The card contains interpretation context, not observed market-data values or a complete backend implementation.
entities:
- entities/atr-bullish.md
concepts:
- concepts/atr-trailing-stop.md
sources:
- id: atr-bullish-54f1aae3daf6babe
  resource: ../../raw/atr-bullish-54f1aae3daf6babe/features/atr-bullish.md
  title: features/atr-bullish.md
---

# ATR Bullish — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **ATR Bullish**, in the **ATR trailing stop** navigation family, as: 1 when ATR sell-stop is present; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^atr-bullish-54f1aae3daf6babe]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^atr-bullish-54f1aae3daf6babe] |
| Historical observations / parameters | ATR(21), multiplier 3; recursive history[^atr-bullish-54f1aae3daf6babe] |
| Publication lag (sessions) | 0[^atr-bullish-54f1aae3daf6babe] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^atr-bullish-54f1aae3daf6babe]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^atr-bullish-54f1aae3daf6babe]
- Read stop-presence flags together with stop distance. A presence flag does not provide the numeric stop price.[^atr-bullish-54f1aae3daf6babe]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^atr-bullish-54f1aae3daf6babe]

## Connections

- [ATR Bullish](../entities/atr-bullish.md) — canonical feature documentation.
- [ATR trailing stop](../concepts/atr-trailing-stop.md) — family interpretation and related measurements.
- [ATR Bearish](atr-bearish-c59c0d4562b580f3.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^atr-bullish-54f1aae3daf6babe]
- [ATR Stop Distance Percent](atr-stop-distance-percent-5e81f2a973ca9db1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^atr-bullish-54f1aae3daf6babe]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^atr-bullish-54f1aae3daf6babe]

[^atr-bullish-54f1aae3daf6babe]: [Original features/atr-bullish.md](../../raw/atr-bullish-54f1aae3daf6babe/features/atr-bullish.md)
<!-- END GENERATED -->

## Human notes

