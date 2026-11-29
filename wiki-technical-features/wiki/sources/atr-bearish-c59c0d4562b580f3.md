---
type: source
title: ATR Bearish — source card
description: 'Reference card for ATR Bearish: definition, scale, history, availability, and interpretation.'
source_id: atr-bearish-c59c0d4562b580f3
corpus: technical-features
original_path: features/atr-bearish.md
raw_file: raw/atr-bearish-c59c0d4562b580f3/features/atr-bearish.md
content_sha256: 82d01da78c902ea461e23e5161beaf6928bb6febba71ff28e1b45d1ac34f0c6b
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
- entities/atr-bearish.md
concepts:
- concepts/atr-trailing-stop.md
sources:
- id: atr-bearish-c59c0d4562b580f3
  resource: ../../raw/atr-bearish-c59c0d4562b580f3/features/atr-bearish.md
  title: features/atr-bearish.md
---

# ATR Bearish — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **ATR Bearish**, in the **ATR trailing stop** navigation family, as: 1 when ATR buy-stop is present; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^atr-bearish-c59c0d4562b580f3]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^atr-bearish-c59c0d4562b580f3] |
| Historical observations / parameters | ATR(21), multiplier 3; recursive history[^atr-bearish-c59c0d4562b580f3] |
| Publication lag (sessions) | 0[^atr-bearish-c59c0d4562b580f3] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^atr-bearish-c59c0d4562b580f3]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^atr-bearish-c59c0d4562b580f3]
- Read stop-presence flags together with stop distance. A presence flag does not provide the numeric stop price.[^atr-bearish-c59c0d4562b580f3]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^atr-bearish-c59c0d4562b580f3]

## Connections

- [ATR Bearish](../entities/atr-bearish.md) — canonical feature documentation.
- [ATR trailing stop](../concepts/atr-trailing-stop.md) — family interpretation and related measurements.
- [ATR Bullish](atr-bullish-54f1aae3daf6babe.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^atr-bearish-c59c0d4562b580f3]
- [ATR Stop Distance Percent](atr-stop-distance-percent-5e81f2a973ca9db1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^atr-bearish-c59c0d4562b580f3]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^atr-bearish-c59c0d4562b580f3]

[^atr-bearish-c59c0d4562b580f3]: [Original features/atr-bearish.md](../../raw/atr-bearish-c59c0d4562b580f3/features/atr-bearish.md)
<!-- END GENERATED -->

## Human notes

