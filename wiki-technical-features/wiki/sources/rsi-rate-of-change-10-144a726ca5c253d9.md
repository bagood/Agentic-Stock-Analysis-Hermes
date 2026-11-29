---
type: source
title: RSI Rate of Change 10 — source card
description: 'Reference card for RSI Rate of Change 10: definition, scale, history, availability, and interpretation.'
source_id: rsi-rate-of-change-10-144a726ca5c253d9
corpus: technical-features
original_path: features/rsi-rate-of-change-10.md
raw_file: raw/rsi-rate-of-change-10-144a726ca5c253d9/features/rsi-rate-of-change-10.md
content_sha256: 77a49884696c79440f557e857e23df357a1a47ece9e06e8afe990ea84b1c5251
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
- entities/rsi-rate-of-change-10.md
concepts:
- concepts/rsi.md
sources:
- id: rsi-rate-of-change-10-144a726ca5c253d9
  resource: ../../raw/rsi-rate-of-change-10-144a726ca5c253d9/features/rsi-rate-of-change-10.md
  title: features/rsi-rate-of-change-10.md
---

# RSI Rate of Change 10 — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **RSI Rate of Change 10**, in the **RSI** navigation family, as: RSI(t) - RSI(t-10); not percentage change[^rsi-rate-of-change-10-144a726ca5c253d9]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | RSI points[^rsi-rate-of-change-10-144a726ca5c253d9] |
| Historical observations / parameters | RSI(14) plus 10-row difference[^rsi-rate-of-change-10-144a726ca5c253d9] |
| Publication lag (sessions) | 0[^rsi-rate-of-change-10-144a726ca5c253d9] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^rsi-rate-of-change-10-144a726ca5c253d9]

## Interpretation notes

- Read 5 as a five-point RSI difference, not a 5% return or percentage change.[^rsi-rate-of-change-10-144a726ca5c253d9]
- Keep RSI levels, point differences, and different lookbacks separate. Use the thresholds stated in each definition rather than substituting other RSI conventions.[^rsi-rate-of-change-10-144a726ca5c253d9]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^rsi-rate-of-change-10-144a726ca5c253d9]

## Connections

- [RSI Rate of Change 10](../entities/rsi-rate-of-change-10.md) — canonical feature documentation.
- [RSI](../concepts/rsi.md) — family interpretation and related measurements.
- [RSI Value](rsi-value-2cdbd18637f678d7.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-rate-of-change-10-144a726ca5c253d9]
- [RSI Rate of Change 5](rsi-rate-of-change-5-f3fdb873e1cd222f.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-rate-of-change-10-144a726ca5c253d9]
- [RSI 21](rsi-21-f6f96a800d686c10.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-rate-of-change-10-144a726ca5c253d9]
- [RSI 7 Minus 21](rsi-7-minus-21-363844a4f10d7903.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-rate-of-change-10-144a726ca5c253d9]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^rsi-rate-of-change-10-144a726ca5c253d9]

[^rsi-rate-of-change-10-144a726ca5c253d9]: [Original features/rsi-rate-of-change-10.md](../../raw/rsi-rate-of-change-10-144a726ca5c253d9/features/rsi-rate-of-change-10.md)
<!-- END GENERATED -->

## Human notes

