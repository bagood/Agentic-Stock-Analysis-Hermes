---
type: source
title: Bear Power Trend — source card
description: 'Reference card for Bear Power Trend: definition, scale, history, availability, and interpretation.'
source_id: bear-power-trend-90757022c08b830a
corpus: technical-features
original_path: features/bear-power-trend.md
raw_file: raw/bear-power-trend-90757022c08b830a/features/bear-power-trend.md
content_sha256: 4eac77c6fd05ecae98be3a100732e18b4fe379cec55b2fac3fe91524bcb4b600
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
- entities/bear-power-trend.md
concepts:
- concepts/elder-ray-bull-and-bear-power.md
sources:
- id: bear-power-trend-90757022c08b830a
  resource: ../../raw/bear-power-trend-90757022c08b830a/features/bear-power-trend.md
  title: features/bear-power-trend.md
---

# Bear Power Trend — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Bear Power Trend**, in the **Elder Ray bull and bear power** navigation family, as: 1 when normalized least-squares slope of previous 10 Bear Power observations < 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^bear-power-trend-90757022c08b830a]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^bear-power-trend-90757022c08b830a] |
| Historical observations / parameters | EMA(13) plus prior 10-row slope[^bear-power-trend-90757022c08b830a] |
| Publication lag (sessions) | 0[^bear-power-trend-90757022c08b830a] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^bear-power-trend-90757022c08b830a]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^bear-power-trend-90757022c08b830a]
- Distinguish power levels, prior-observation slopes, and the share of positive or negative observations. These describe different aspects of the same underlying series.[^bear-power-trend-90757022c08b830a]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^bear-power-trend-90757022c08b830a]

## Connections

- [Bear Power Trend](../entities/bear-power-trend.md) — canonical feature documentation.
- [Elder Ray bull and bear power](../concepts/elder-ray-bull-and-bear-power.md) — family interpretation and related measurements.
- [Bear Power 80% Negatives](bear-power-80-percent-negatives-ea02438151e0e5ea.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bear-power-trend-90757022c08b830a]
- [Bear Power Percent](bear-power-percent-df8184ee34c80864.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bear-power-trend-90757022c08b830a]
- [Bull Power Up Trend](bull-power-up-trend-7ce3628187c9ce86.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bear-power-trend-90757022c08b830a]
- [Bull Power Percent](bull-power-percent-ef75eafe36ab89a0.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bear-power-trend-90757022c08b830a]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^bear-power-trend-90757022c08b830a]

[^bear-power-trend-90757022c08b830a]: [Original features/bear-power-trend.md](../../raw/bear-power-trend-90757022c08b830a/features/bear-power-trend.md)
<!-- END GENERATED -->

## Human notes

