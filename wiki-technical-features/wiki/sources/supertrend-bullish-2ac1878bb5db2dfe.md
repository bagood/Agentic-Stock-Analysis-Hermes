---
type: source
title: SuperTrend Bullish — source card
description: 'Reference card for SuperTrend Bullish: definition, scale, history, availability, and interpretation.'
source_id: supertrend-bullish-2ac1878bb5db2dfe
corpus: technical-features
original_path: features/supertrend-bullish.md
raw_file: raw/supertrend-bullish-2ac1878bb5db2dfe/features/supertrend-bullish.md
content_sha256: bc9a49559f362cf1b187c2b5cd0ed0f8f5f6ef85014e020c004913daa129bbf3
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
- entities/supertrend-bullish.md
concepts:
- concepts/supertrend.md
sources:
- id: supertrend-bullish-2ac1878bb5db2dfe
  resource: ../../raw/supertrend-bullish-2ac1878bb5db2dfe/features/supertrend-bullish.md
  title: features/supertrend-bullish.md
---

# SuperTrend Bullish — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **SuperTrend Bullish**, in the **SuperTrend** navigation family, as: 1 when SuperTrend lower band is present; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^supertrend-bullish-2ac1878bb5db2dfe]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^supertrend-bullish-2ac1878bb5db2dfe] |
| Historical observations / parameters | ATR(10), multiplier 3; recursive history[^supertrend-bullish-2ac1878bb5db2dfe] |
| Publication lag (sessions) | 0[^supertrend-bullish-2ac1878bb5db2dfe] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^supertrend-bullish-2ac1878bb5db2dfe]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^supertrend-bullish-2ac1878bb5db2dfe]
- Use the Bullish and Bearish flags to identify the reported band state. The Change flag records a state change without specifying its direction.[^supertrend-bullish-2ac1878bb5db2dfe]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^supertrend-bullish-2ac1878bb5db2dfe]

## Connections

- [SuperTrend Bullish](../entities/supertrend-bullish.md) — canonical feature documentation.
- [SuperTrend](../concepts/supertrend.md) — family interpretation and related measurements.
- [SuperTrend Change](supertrend-change-65124dcb95db1c11.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^supertrend-bullish-2ac1878bb5db2dfe]
- [SuperTrend Bearish](supertrend-bearish-baa1cce2ca460769.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^supertrend-bullish-2ac1878bb5db2dfe]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^supertrend-bullish-2ac1878bb5db2dfe]

[^supertrend-bullish-2ac1878bb5db2dfe]: [Original features/supertrend-bullish.md](../../raw/supertrend-bullish-2ac1878bb5db2dfe/features/supertrend-bullish.md)
<!-- END GENERATED -->

## Human notes

