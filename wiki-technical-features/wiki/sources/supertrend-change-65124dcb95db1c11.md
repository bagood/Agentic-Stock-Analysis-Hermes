---
type: source
title: SuperTrend Change — source card
description: 'Reference card for SuperTrend Change: definition, scale, history, availability, and interpretation.'
source_id: supertrend-change-65124dcb95db1c11
corpus: technical-features
original_path: features/supertrend-change.md
raw_file: raw/supertrend-change-65124dcb95db1c11/features/supertrend-change.md
content_sha256: 041b001d2952d440a2d73ea1adc5420f8013ccb54b069b0ba4d135d4dab8b630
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
- entities/supertrend-change.md
concepts:
- concepts/supertrend.md
sources:
- id: supertrend-change-65124dcb95db1c11
  resource: ../../raw/supertrend-change-65124dcb95db1c11/features/supertrend-change.md
  title: features/supertrend-change.md
---

# SuperTrend Change — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **SuperTrend Change**, in the **SuperTrend** navigation family, as: 1 when Bullish flag changes from previous row (initial diff filled with 0); 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^supertrend-change-65124dcb95db1c11]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^supertrend-change-65124dcb95db1c11] |
| Historical observations / parameters | ATR(10) plus previous state[^supertrend-change-65124dcb95db1c11] |
| Publication lag (sessions) | 0[^supertrend-change-65124dcb95db1c11] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^supertrend-change-65124dcb95db1c11]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^supertrend-change-65124dcb95db1c11]
- Use the corresponding level or state features to identify the direction of the change.[^supertrend-change-65124dcb95db1c11]
- Use the Bullish and Bearish flags to identify the reported band state. The Change flag records a state change without specifying its direction.[^supertrend-change-65124dcb95db1c11]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^supertrend-change-65124dcb95db1c11]

## Connections

- [SuperTrend Change](../entities/supertrend-change.md) — canonical feature documentation.
- [SuperTrend](../concepts/supertrend.md) — family interpretation and related measurements.
- [SuperTrend Bullish](supertrend-bullish-2ac1878bb5db2dfe.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^supertrend-change-65124dcb95db1c11]
- [SuperTrend Bearish](supertrend-bearish-baa1cce2ca460769.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^supertrend-change-65124dcb95db1c11]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^supertrend-change-65124dcb95db1c11]

[^supertrend-change-65124dcb95db1c11]: [Original features/supertrend-change.md](../../raw/supertrend-change-65124dcb95db1c11/features/supertrend-change.md)
<!-- END GENERATED -->

## Human notes

