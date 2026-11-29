---
type: source
title: OBV to MA20 Ratio — source card
description: 'Reference card for OBV to MA20 Ratio: definition, scale, history, availability, and interpretation.'
source_id: obv-to-ma20-ratio-c2d23566c19a630d
corpus: technical-features
original_path: features/obv-to-ma20-ratio.md
raw_file: raw/obv-to-ma20-ratio-c2d23566c19a630d/features/obv-to-ma20-ratio.md
content_sha256: ffc84bbbfba977a65280240676b133326b3c00bdadbee64d1f3b91c50b96ad89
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
- entities/obv-to-ma20-ratio.md
concepts:
- concepts/on-balance-volume.md
sources:
- id: obv-to-ma20-ratio-c2d23566c19a630d
  resource: ../../raw/obv-to-ma20-ratio-c2d23566c19a630d/features/obv-to-ma20-ratio.md
  title: features/obv-to-ma20-ratio.md
---

# OBV to MA20 Ratio — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **OBV to MA20 Ratio**, in the **On Balance Volume** navigation family, as: OBV / mean(OBV,20)[^obv-to-ma20-ratio-c2d23566c19a630d]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | dimensionless ratio[^obv-to-ma20-ratio-c2d23566c19a630d] |
| Historical observations / parameters | cumulative history plus 20 rows[^obv-to-ma20-ratio-c2d23566c19a630d] |
| Publication lag (sessions) | 0[^obv-to-ma20-ratio-c2d23566c19a630d] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^obv-to-ma20-ratio-c2d23566c19a630d]

## Interpretation notes

- Interpret the ratio using its stated numerator and denominator. A value of 1 is equality of those quantities, not automatically a neutral market signal.[^obv-to-ma20-ratio-c2d23566c19a630d]
- The denominator is the mean of signed cumulative OBV, not its mean absolute value. A ratio above 1 alone does not establish positive OBV or accumulation.[^obv-to-ma20-ratio-c2d23566c19a630d]
- Distinguish cumulative OBV slope, its ratio to a moving average, and normalized change. Cumulative history and denominator choice affect interpretation.[^obv-to-ma20-ratio-c2d23566c19a630d]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^obv-to-ma20-ratio-c2d23566c19a630d]

## Connections

- [OBV to MA20 Ratio](../entities/obv-to-ma20-ratio.md) — canonical feature documentation.
- [On Balance Volume](../concepts/on-balance-volume.md) — family interpretation and related measurements.
- [OBV Change 5D Normalized](obv-change-5d-normalized-346855859db0b4ed.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^obv-to-ma20-ratio-c2d23566c19a630d]
- [On Balance Volume Increasing](on-balance-volume-increasing-819bc7853f9f5b54.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^obv-to-ma20-ratio-c2d23566c19a630d]
- [On Balance Volume Decreasing](on-balance-volume-decreasing-c4840f6fa222e994.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^obv-to-ma20-ratio-c2d23566c19a630d]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^obv-to-ma20-ratio-c2d23566c19a630d]

[^obv-to-ma20-ratio-c2d23566c19a630d]: [Original features/obv-to-ma20-ratio.md](../../raw/obv-to-ma20-ratio-c2d23566c19a630d/features/obv-to-ma20-ratio.md)
<!-- END GENERATED -->

## Human notes

