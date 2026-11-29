---
type: source
title: OBV Change 5D Normalized — source card
description: 'Reference card for OBV Change 5D Normalized: definition, scale, history, availability, and interpretation.'
source_id: obv-change-5d-normalized-346855859db0b4ed
corpus: technical-features
original_path: features/obv-change-5d-normalized.md
raw_file: raw/obv-change-5d-normalized-346855859db0b4ed/features/obv-change-5d-normalized.md
content_sha256: 1e194716966bf3daca8240fe45b2e673b982931be573a1682bb155efa66e70d9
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
- entities/obv-change-5d-normalized.md
concepts:
- concepts/on-balance-volume.md
sources:
- id: obv-change-5d-normalized-346855859db0b4ed
  resource: ../../raw/obv-change-5d-normalized-346855859db0b4ed/features/obv-change-5d-normalized.md
  title: features/obv-change-5d-normalized.md
---

# OBV Change 5D Normalized — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **OBV Change 5D Normalized**, in the **On Balance Volume** navigation family, as: (OBV(t)-OBV(t-5)) / mean(abs(OBV),20)[^obv-change-5d-normalized-346855859db0b4ed]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | dimensionless ratio[^obv-change-5d-normalized-346855859db0b4ed] |
| Historical observations / parameters | cumulative history plus 20 rows and 5-row difference[^obv-change-5d-normalized-346855859db0b4ed] |
| Publication lag (sessions) | 0[^obv-change-5d-normalized-346855859db0b4ed] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^obv-change-5d-normalized-346855859db0b4ed]

## Interpretation notes

- Interpret the ratio using its stated numerator and denominator. A value of 1 is equality of those quantities, not automatically a neutral market signal.[^obv-change-5d-normalized-346855859db0b4ed]
- Distinguish cumulative OBV slope, its ratio to a moving average, and normalized change. Cumulative history and denominator choice affect interpretation.[^obv-change-5d-normalized-346855859db0b4ed]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^obv-change-5d-normalized-346855859db0b4ed]

## Connections

- [OBV Change 5D Normalized](../entities/obv-change-5d-normalized.md) — canonical feature documentation.
- [On Balance Volume](../concepts/on-balance-volume.md) — family interpretation and related measurements.
- [OBV to MA20 Ratio](obv-to-ma20-ratio-c2d23566c19a630d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^obv-change-5d-normalized-346855859db0b4ed]
- [On Balance Volume Increasing](on-balance-volume-increasing-819bc7853f9f5b54.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^obv-change-5d-normalized-346855859db0b4ed]
- [On Balance Volume Decreasing](on-balance-volume-decreasing-c4840f6fa222e994.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^obv-change-5d-normalized-346855859db0b4ed]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^obv-change-5d-normalized-346855859db0b4ed]

[^obv-change-5d-normalized-346855859db0b4ed]: [Original features/obv-change-5d-normalized.md](../../raw/obv-change-5d-normalized-346855859db0b4ed/features/obv-change-5d-normalized.md)
<!-- END GENERATED -->

## Human notes

