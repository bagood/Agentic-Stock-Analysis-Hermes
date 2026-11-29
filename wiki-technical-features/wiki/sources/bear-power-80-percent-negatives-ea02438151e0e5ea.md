---
type: source
title: Bear Power 80% Negatives — source card
description: 'Reference card for Bear Power 80% Negatives: definition, scale, history, availability, and interpretation.'
source_id: bear-power-80-percent-negatives-ea02438151e0e5ea
corpus: technical-features
original_path: features/bear-power-80-percent-negatives.md
raw_file: raw/bear-power-80-percent-negatives-ea02438151e0e5ea/features/bear-power-80-percent-negatives.md
content_sha256: f4cd9658dd300a9623bd43b54cc02cf780dfb7f755e27684583c7f8dcb5145fa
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
- entities/bear-power-80-percent-negatives.md
concepts:
- concepts/elder-ray-bull-and-bear-power.md
sources:
- id: bear-power-80-percent-negatives-ea02438151e0e5ea
  resource: ../../raw/bear-power-80-percent-negatives-ea02438151e0e5ea/features/bear-power-80-percent-negatives.md
  title: features/bear-power-80-percent-negatives.md
---

# Bear Power 80% Negatives — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Bear Power 80% Negatives**, in the **Elder Ray bull and bear power** navigation family, as: 1 when at least 8 of previous 10 Bear Power observations are < 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^bear-power-80-percent-negatives-ea02438151e0e5ea]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^bear-power-80-percent-negatives-ea02438151e0e5ea] |
| Historical observations / parameters | EMA(13) plus prior 10 rows[^bear-power-80-percent-negatives-ea02438151e0e5ea] |
| Publication lag (sessions) | 0[^bear-power-80-percent-negatives-ea02438151e0e5ea] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^bear-power-80-percent-negatives-ea02438151e0e5ea]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^bear-power-80-percent-negatives-ea02438151e0e5ea]
- Distinguish power levels, prior-observation slopes, and the share of positive or negative observations. These describe different aspects of the same underlying series.[^bear-power-80-percent-negatives-ea02438151e0e5ea]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^bear-power-80-percent-negatives-ea02438151e0e5ea]

## Connections

- [Bear Power 80% Negatives](../entities/bear-power-80-percent-negatives.md) — canonical feature documentation.
- [Elder Ray bull and bear power](../concepts/elder-ray-bull-and-bear-power.md) — family interpretation and related measurements.
- [Bull Power 80% Positives](bull-power-80-percent-positives-7ac31a2a580830e5.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bear-power-80-percent-negatives-ea02438151e0e5ea]
- [Bear Power Trend](bear-power-trend-90757022c08b830a.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bear-power-80-percent-negatives-ea02438151e0e5ea]
- [Bear Power Percent](bear-power-percent-df8184ee34c80864.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bear-power-80-percent-negatives-ea02438151e0e5ea]
- [Bull Power Up Trend](bull-power-up-trend-7ce3628187c9ce86.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bear-power-80-percent-negatives-ea02438151e0e5ea]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^bear-power-80-percent-negatives-ea02438151e0e5ea]

[^bear-power-80-percent-negatives-ea02438151e0e5ea]: [Original features/bear-power-80-percent-negatives.md](../../raw/bear-power-80-percent-negatives-ea02438151e0e5ea/features/bear-power-80-percent-negatives.md)
<!-- END GENERATED -->

## Human notes

