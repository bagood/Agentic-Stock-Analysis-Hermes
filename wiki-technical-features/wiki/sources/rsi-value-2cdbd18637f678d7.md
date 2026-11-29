---
type: source
title: RSI Value — source card
description: 'Reference card for RSI Value: definition, scale, history, availability, and interpretation.'
source_id: rsi-value-2cdbd18637f678d7
corpus: technical-features
original_path: features/rsi-value.md
raw_file: raw/rsi-value-2cdbd18637f678d7/features/rsi-value.md
content_sha256: 4ce54c8586b69206149afcc63c880cc3439a0a26fa03ef26f58f58cabdb2e243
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
- entities/rsi-value.md
concepts:
- concepts/rsi.md
sources:
- id: rsi-value-2cdbd18637f678d7
  resource: ../../raw/rsi-value-2cdbd18637f678d7/features/rsi-value.md
  title: features/rsi-value.md
---

# RSI Value — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **RSI Value**, in the **RSI** navigation family, as: Relative strength index[^rsi-value-2cdbd18637f678d7]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | points 0..100[^rsi-value-2cdbd18637f678d7] |
| Historical observations / parameters | 14; recursive smoothing[^rsi-value-2cdbd18637f678d7] |
| Publication lag (sessions) | 0[^rsi-value-2cdbd18637f678d7] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^rsi-value-2cdbd18637f678d7]

## Interpretation notes

- Keep RSI levels, point differences, and different lookbacks separate. Use the thresholds stated in each definition rather than substituting other RSI conventions.[^rsi-value-2cdbd18637f678d7]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^rsi-value-2cdbd18637f678d7]

## Connections

- [RSI Value](../entities/rsi-value.md) — canonical feature documentation.
- [RSI](../concepts/rsi.md) — family interpretation and related measurements.
- [RSI 21](rsi-21-f6f96a800d686c10.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-value-2cdbd18637f678d7]
- [RSI Rate of Change 5](rsi-rate-of-change-5-f3fdb873e1cd222f.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-value-2cdbd18637f678d7]
- [RSI 7 Minus 21](rsi-7-minus-21-363844a4f10d7903.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-value-2cdbd18637f678d7]
- [RSI Up Trend](rsi-up-trend-a1c5a089b82836de.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^rsi-value-2cdbd18637f678d7]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^rsi-value-2cdbd18637f678d7]

[^rsi-value-2cdbd18637f678d7]: [Original features/rsi-value.md](../../raw/rsi-value-2cdbd18637f678d7/features/rsi-value.md)
<!-- END GENERATED -->

## Human notes

