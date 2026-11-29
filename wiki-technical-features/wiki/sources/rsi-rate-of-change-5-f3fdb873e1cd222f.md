---
type: source
title: RSI Rate of Change 5 — source card
description: 'Reference card for RSI Rate of Change 5: definition, scale, history, availability, and interpretation.'
source_id: rsi-rate-of-change-5-f3fdb873e1cd222f
corpus: technical-features
original_path: features/rsi-rate-of-change-5.md
raw_file: raw/rsi-rate-of-change-5-f3fdb873e1cd222f/features/rsi-rate-of-change-5.md
content_sha256: 486d9a316b66f91559febba5f5900d7a3c33da837c2c0f711b8a6b3f7dafb1aa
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
- entities/rsi-rate-of-change-5.md
concepts:
- concepts/rsi.md
sources:
- id: rsi-rate-of-change-5-f3fdb873e1cd222f
  resource: ../../raw/rsi-rate-of-change-5-f3fdb873e1cd222f/features/rsi-rate-of-change-5.md
  title: features/rsi-rate-of-change-5.md
---

# RSI Rate of Change 5 — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **RSI Rate of Change 5**, in the **RSI** navigation family, as: RSI(t) - RSI(t-5); not percentage change[^rsi-rate-of-change-5-f3fdb873e1cd222f]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | RSI points[^rsi-rate-of-change-5-f3fdb873e1cd222f] |
| Historical observations / parameters | RSI(14) plus 5-row difference[^rsi-rate-of-change-5-f3fdb873e1cd222f] |
| Publication lag (sessions) | 0[^rsi-rate-of-change-5-f3fdb873e1cd222f] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^rsi-rate-of-change-5-f3fdb873e1cd222f]

## Interpretation notes

- Read 5 as a five-point RSI difference, not a 5% return or percentage change.[^rsi-rate-of-change-5-f3fdb873e1cd222f]
- Keep RSI levels, point differences, and different lookbacks separate. Use the thresholds stated in each definition rather than substituting other RSI conventions.[^rsi-rate-of-change-5-f3fdb873e1cd222f]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^rsi-rate-of-change-5-f3fdb873e1cd222f]

## Connections

- [RSI Rate of Change 5](../entities/rsi-rate-of-change-5.md) — canonical feature documentation.
- [RSI](../concepts/rsi.md) — family interpretation and related measurements.
- [RSI Value](rsi-value-2cdbd18637f678d7.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-rate-of-change-5-f3fdb873e1cd222f]
- [RSI Rate of Change 10](rsi-rate-of-change-10-144a726ca5c253d9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-rate-of-change-5-f3fdb873e1cd222f]
- [RSI 21](rsi-21-f6f96a800d686c10.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-rate-of-change-5-f3fdb873e1cd222f]
- [RSI 7 Minus 21](rsi-7-minus-21-363844a4f10d7903.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-rate-of-change-5-f3fdb873e1cd222f]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^rsi-rate-of-change-5-f3fdb873e1cd222f]

[^rsi-rate-of-change-5-f3fdb873e1cd222f]: [Original features/rsi-rate-of-change-5.md](../../raw/rsi-rate-of-change-5-f3fdb873e1cd222f/features/rsi-rate-of-change-5.md)
<!-- END GENERATED -->

## Human notes

