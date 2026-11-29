---
type: source
title: Bull Power Percent — source card
description: 'Reference card for Bull Power Percent: definition, scale, history, availability, and interpretation.'
source_id: bull-power-percent-ef75eafe36ab89a0
corpus: technical-features
original_path: features/bull-power-percent.md
raw_file: raw/bull-power-percent-ef75eafe36ab89a0/features/bull-power-percent.md
content_sha256: 08bab6335efaa55a22b967ce5e7e0e8e575ef13e0765366df12422aa6bd92e9d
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
- entities/bull-power-percent.md
concepts:
- concepts/elder-ray-bull-and-bear-power.md
sources:
- id: bull-power-percent-ef75eafe36ab89a0
  resource: ../../raw/bull-power-percent-ef75eafe36ab89a0/features/bull-power-percent.md
  title: features/bull-power-percent.md
---

# Bull Power Percent — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Bull Power Percent**, in the **Elder Ray bull and bear power** navigation family, as: (High - EMA13) / Close[^bull-power-percent-ef75eafe36ab89a0]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^bull-power-percent-ef75eafe36ab89a0] |
| Historical observations / parameters | EMA(13); recursive history[^bull-power-percent-ef75eafe36ab89a0] |
| Publication lag (sessions) | 0[^bull-power-percent-ef75eafe36ab89a0] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^bull-power-percent-ef75eafe36ab89a0]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^bull-power-percent-ef75eafe36ab89a0]
- Distinguish power levels, prior-observation slopes, and the share of positive or negative observations. These describe different aspects of the same underlying series.[^bull-power-percent-ef75eafe36ab89a0]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^bull-power-percent-ef75eafe36ab89a0]

## Connections

- [Bull Power Percent](../entities/bull-power-percent.md) — canonical feature documentation.
- [Elder Ray bull and bear power](../concepts/elder-ray-bull-and-bear-power.md) — family interpretation and related measurements.
- [Bull Power Up Trend](bull-power-up-trend-7ce3628187c9ce86.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bull-power-percent-ef75eafe36ab89a0]
- [Bull Power 80% Positives](bull-power-80-percent-positives-7ac31a2a580830e5.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bull-power-percent-ef75eafe36ab89a0]
- [Bear Power Percent](bear-power-percent-df8184ee34c80864.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bull-power-percent-ef75eafe36ab89a0]
- [Bear Power 80% Negatives](bear-power-80-percent-negatives-ea02438151e0e5ea.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bull-power-percent-ef75eafe36ab89a0]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^bull-power-percent-ef75eafe36ab89a0]

[^bull-power-percent-ef75eafe36ab89a0]: [Original features/bull-power-percent.md](../../raw/bull-power-percent-ef75eafe36ab89a0/features/bull-power-percent.md)
<!-- END GENERATED -->

## Human notes

