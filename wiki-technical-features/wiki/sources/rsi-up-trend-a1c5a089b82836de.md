---
type: source
title: RSI Up Trend — source card
description: 'Reference card for RSI Up Trend: definition, scale, history, availability, and interpretation.'
source_id: rsi-up-trend-a1c5a089b82836de
corpus: technical-features
original_path: features/rsi-up-trend.md
raw_file: raw/rsi-up-trend-a1c5a089b82836de/features/rsi-up-trend.md
content_sha256: 928dc2fcdc125810b6b414994dad7a627e18ec7a92018f32a73000a011309ccf
created: '2026-11-14T01:54:34Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T01:59:03Z'
coverage:
  complete: true
  total_lines: 35
  ranges:
  - - 1
    - 35
limitations:
- The card contains interpretation context, not observed market-data values or a complete backend implementation.
entities:
- entities/rsi-up-trend.md
concepts:
- concepts/rsi.md
sources:
- id: rsi-up-trend-a1c5a089b82836de
  resource: ../../raw/rsi-up-trend-a1c5a089b82836de/features/rsi-up-trend.md
  title: features/rsi-up-trend.md
---

# RSI Up Trend — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **RSI Up Trend**, in the **RSI** navigation family, as: 1 when RSI >= 65; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^rsi-up-trend-a1c5a089b82836de]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^rsi-up-trend-a1c5a089b82836de] |
| Historical observations / parameters | 14 trading observation(s)[^rsi-up-trend-a1c5a089b82836de] |
| Publication lag (sessions) | 0[^rsi-up-trend-a1c5a089b82836de] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^rsi-up-trend-a1c5a089b82836de]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^rsi-up-trend-a1c5a089b82836de]
- Keep RSI levels, point differences, and different lookbacks separate. Use the thresholds stated in each definition rather than substituting other RSI conventions.[^rsi-up-trend-a1c5a089b82836de]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^rsi-up-trend-a1c5a089b82836de]

## Connections

- [RSI Up Trend](../entities/rsi-up-trend.md) — canonical feature documentation.
- [RSI](../concepts/rsi.md) — family interpretation and related measurements.
- [RSI Value](rsi-value-2cdbd18637f678d7.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-up-trend-a1c5a089b82836de]
- [RSI Down Trend](rsi-down-trend-743eb4b75b660dfd.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-up-trend-a1c5a089b82836de]
- [RSI 21](rsi-21-f6f96a800d686c10.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-up-trend-a1c5a089b82836de]
- [RSI Rate of Change 5](rsi-rate-of-change-5-f3fdb873e1cd222f.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-up-trend-a1c5a089b82836de]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^rsi-up-trend-a1c5a089b82836de]

[^rsi-up-trend-a1c5a089b82836de]: [Original features/rsi-up-trend.md](../../raw/rsi-up-trend-a1c5a089b82836de/features/rsi-up-trend.md)
<!-- END GENERATED -->

## Human notes

