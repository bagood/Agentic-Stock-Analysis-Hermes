---
type: source
title: Bull Power Up Trend — source card
description: 'Reference card for Bull Power Up Trend: definition, scale, history, availability, and interpretation.'
source_id: bull-power-up-trend-7ce3628187c9ce86
corpus: technical-features
original_path: features/bull-power-up-trend.md
raw_file: raw/bull-power-up-trend-7ce3628187c9ce86/features/bull-power-up-trend.md
content_sha256: 18213b9b0422e8305d95bdf5dfc006ae47528cbe1b48d6a58c4bf725df85f504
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
- entities/bull-power-up-trend.md
concepts:
- concepts/elder-ray-bull-and-bear-power.md
sources:
- id: bull-power-up-trend-7ce3628187c9ce86
  resource: ../../raw/bull-power-up-trend-7ce3628187c9ce86/features/bull-power-up-trend.md
  title: features/bull-power-up-trend.md
---

# Bull Power Up Trend — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Bull Power Up Trend**, in the **Elder Ray bull and bear power** navigation family, as: 1 when normalized least-squares slope of previous 10 Bull Power observations > 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^bull-power-up-trend-7ce3628187c9ce86]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^bull-power-up-trend-7ce3628187c9ce86] |
| Historical observations / parameters | EMA(13) plus prior 10-row slope[^bull-power-up-trend-7ce3628187c9ce86] |
| Publication lag (sessions) | 0[^bull-power-up-trend-7ce3628187c9ce86] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^bull-power-up-trend-7ce3628187c9ce86]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^bull-power-up-trend-7ce3628187c9ce86]
- Distinguish power levels, prior-observation slopes, and the share of positive or negative observations. These describe different aspects of the same underlying series.[^bull-power-up-trend-7ce3628187c9ce86]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^bull-power-up-trend-7ce3628187c9ce86]

## Connections

- [Bull Power Up Trend](../entities/bull-power-up-trend.md) — canonical feature documentation.
- [Elder Ray bull and bear power](../concepts/elder-ray-bull-and-bear-power.md) — family interpretation and related measurements.
- [Bull Power Percent](bull-power-percent-ef75eafe36ab89a0.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bull-power-up-trend-7ce3628187c9ce86]
- [Bull Power 80% Positives](bull-power-80-percent-positives-7ac31a2a580830e5.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bull-power-up-trend-7ce3628187c9ce86]
- [Bear Power Trend](bear-power-trend-90757022c08b830a.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bull-power-up-trend-7ce3628187c9ce86]
- [Bear Power 80% Negatives](bear-power-80-percent-negatives-ea02438151e0e5ea.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bull-power-up-trend-7ce3628187c9ce86]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^bull-power-up-trend-7ce3628187c9ce86]

[^bull-power-up-trend-7ce3628187c9ce86]: [Original features/bull-power-up-trend.md](../../raw/bull-power-up-trend-7ce3628187c9ce86/features/bull-power-up-trend.md)
<!-- END GENERATED -->

## Human notes

