---
type: source
title: SuperTrend Bearish — source card
description: 'Reference card for SuperTrend Bearish: definition, scale, history, availability, and interpretation.'
source_id: supertrend-bearish-baa1cce2ca460769
corpus: technical-features
original_path: features/supertrend-bearish.md
raw_file: raw/supertrend-bearish-baa1cce2ca460769/features/supertrend-bearish.md
content_sha256: f63e8ab9fd93a1e005d287101a8400674976b1eddcc2cf4b5af6398a2057980d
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
- entities/supertrend-bearish.md
concepts:
- concepts/supertrend.md
sources:
- id: supertrend-bearish-baa1cce2ca460769
  resource: ../../raw/supertrend-bearish-baa1cce2ca460769/features/supertrend-bearish.md
  title: features/supertrend-bearish.md
---

# SuperTrend Bearish — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **SuperTrend Bearish**, in the **SuperTrend** navigation family, as: 1 when SuperTrend upper band is present; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^supertrend-bearish-baa1cce2ca460769]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^supertrend-bearish-baa1cce2ca460769] |
| Historical observations / parameters | ATR(10), multiplier 3; recursive history[^supertrend-bearish-baa1cce2ca460769] |
| Publication lag (sessions) | 0[^supertrend-bearish-baa1cce2ca460769] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^supertrend-bearish-baa1cce2ca460769]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^supertrend-bearish-baa1cce2ca460769]
- Use the Bullish and Bearish flags to identify the reported band state. The Change flag records a state change without specifying its direction.[^supertrend-bearish-baa1cce2ca460769]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^supertrend-bearish-baa1cce2ca460769]

## Connections

- [SuperTrend Bearish](../entities/supertrend-bearish.md) — canonical feature documentation.
- [SuperTrend](../concepts/supertrend.md) — family interpretation and related measurements.
- [SuperTrend Change](supertrend-change-65124dcb95db1c11.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^supertrend-bearish-baa1cce2ca460769]
- [SuperTrend Bullish](supertrend-bullish-2ac1878bb5db2dfe.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^supertrend-bearish-baa1cce2ca460769]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^supertrend-bearish-baa1cce2ca460769]

[^supertrend-bearish-baa1cce2ca460769]: [Original features/supertrend-bearish.md](../../raw/supertrend-bearish-baa1cce2ca460769/features/supertrend-bearish.md)
<!-- END GENERATED -->

## Human notes

