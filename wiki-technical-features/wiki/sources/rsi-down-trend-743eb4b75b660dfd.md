---
type: source
title: RSI Down Trend — source card
description: 'Reference card for RSI Down Trend: definition, scale, history, availability, and interpretation.'
source_id: rsi-down-trend-743eb4b75b660dfd
corpus: technical-features
original_path: features/rsi-down-trend.md
raw_file: raw/rsi-down-trend-743eb4b75b660dfd/features/rsi-down-trend.md
content_sha256: 8c25ed660052e80162906938d201b05cf8550e8fa5cae56ceae6c5ce0b6f93dc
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
- entities/rsi-down-trend.md
concepts:
- concepts/rsi.md
sources:
- id: rsi-down-trend-743eb4b75b660dfd
  resource: ../../raw/rsi-down-trend-743eb4b75b660dfd/features/rsi-down-trend.md
  title: features/rsi-down-trend.md
---

# RSI Down Trend — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **RSI Down Trend**, in the **RSI** navigation family, as: 1 when RSI <= 35; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^rsi-down-trend-743eb4b75b660dfd]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^rsi-down-trend-743eb4b75b660dfd] |
| Historical observations / parameters | 14 trading observation(s)[^rsi-down-trend-743eb4b75b660dfd] |
| Publication lag (sessions) | 0[^rsi-down-trend-743eb4b75b660dfd] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^rsi-down-trend-743eb4b75b660dfd]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^rsi-down-trend-743eb4b75b660dfd]
- Keep RSI levels, point differences, and different lookbacks separate. Use the thresholds stated in each definition rather than substituting other RSI conventions.[^rsi-down-trend-743eb4b75b660dfd]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^rsi-down-trend-743eb4b75b660dfd]

## Connections

- [RSI Down Trend](../entities/rsi-down-trend.md) — canonical feature documentation.
- [RSI](../concepts/rsi.md) — family interpretation and related measurements.
- [RSI Value](rsi-value-2cdbd18637f678d7.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-down-trend-743eb4b75b660dfd]
- [RSI Up Trend](rsi-up-trend-a1c5a089b82836de.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-down-trend-743eb4b75b660dfd]
- [RSI 21](rsi-21-f6f96a800d686c10.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-down-trend-743eb4b75b660dfd]
- [RSI Rate of Change 5](rsi-rate-of-change-5-f3fdb873e1cd222f.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-down-trend-743eb4b75b660dfd]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^rsi-down-trend-743eb4b75b660dfd]

[^rsi-down-trend-743eb4b75b660dfd]: [Original features/rsi-down-trend.md](../../raw/rsi-down-trend-743eb4b75b660dfd/features/rsi-down-trend.md)
<!-- END GENERATED -->

## Human notes

