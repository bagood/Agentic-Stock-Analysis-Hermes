---
type: source
title: Bear Power Percent — source card
description: 'Reference card for Bear Power Percent: definition, scale, history, availability, and interpretation.'
source_id: bear-power-percent-df8184ee34c80864
corpus: technical-features
original_path: features/bear-power-percent.md
raw_file: raw/bear-power-percent-df8184ee34c80864/features/bear-power-percent.md
content_sha256: 032bf2bbf9fa63d686cb48036777011c53b7669b6cf163a84a894e8d09fb92f4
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
- entities/bear-power-percent.md
concepts:
- concepts/elder-ray-bull-and-bear-power.md
sources:
- id: bear-power-percent-df8184ee34c80864
  resource: ../../raw/bear-power-percent-df8184ee34c80864/features/bear-power-percent.md
  title: features/bear-power-percent.md
---

# Bear Power Percent — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Bear Power Percent**, in the **Elder Ray bull and bear power** navigation family, as: (Low - EMA13) / Close[^bear-power-percent-df8184ee34c80864]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^bear-power-percent-df8184ee34c80864] |
| Historical observations / parameters | EMA(13); recursive history[^bear-power-percent-df8184ee34c80864] |
| Publication lag (sessions) | 0[^bear-power-percent-df8184ee34c80864] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^bear-power-percent-df8184ee34c80864]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^bear-power-percent-df8184ee34c80864]
- Distinguish power levels, prior-observation slopes, and the share of positive or negative observations. These describe different aspects of the same underlying series.[^bear-power-percent-df8184ee34c80864]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^bear-power-percent-df8184ee34c80864]

## Connections

- [Bear Power Percent](../entities/bear-power-percent.md) — canonical feature documentation.
- [Elder Ray bull and bear power](../concepts/elder-ray-bull-and-bear-power.md) — family interpretation and related measurements.
- [Bear Power 80% Negatives](bear-power-80-percent-negatives-ea02438151e0e5ea.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bear-power-percent-df8184ee34c80864]
- [Bear Power Trend](bear-power-trend-90757022c08b830a.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bear-power-percent-df8184ee34c80864]
- [Bull Power Percent](bull-power-percent-ef75eafe36ab89a0.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bear-power-percent-df8184ee34c80864]
- [Bull Power Up Trend](bull-power-up-trend-7ce3628187c9ce86.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bear-power-percent-df8184ee34c80864]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^bear-power-percent-df8184ee34c80864]

[^bear-power-percent-df8184ee34c80864]: [Original features/bear-power-percent.md](../../raw/bear-power-percent-df8184ee34c80864/features/bear-power-percent.md)
<!-- END GENERATED -->

## Human notes

