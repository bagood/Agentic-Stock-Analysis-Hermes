---
type: source
title: On Balance Volume Decreasing — source card
description: 'Reference card for On Balance Volume Decreasing: definition, scale, history, availability, and interpretation.'
source_id: on-balance-volume-decreasing-c4840f6fa222e994
corpus: technical-features
original_path: features/on-balance-volume-decreasing.md
raw_file: raw/on-balance-volume-decreasing-c4840f6fa222e994/features/on-balance-volume-decreasing.md
content_sha256: 79ad8955f77c44b6ed9482aa245855f3e311c284f5fd11a26aab3fe363a2f228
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
- entities/on-balance-volume-decreasing.md
concepts:
- concepts/on-balance-volume.md
sources:
- id: on-balance-volume-decreasing-c4840f6fa222e994
  resource: ../../raw/on-balance-volume-decreasing-c4840f6fa222e994/features/on-balance-volume-decreasing.md
  title: features/on-balance-volume-decreasing.md
---

# On Balance Volume Decreasing — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **On Balance Volume Decreasing**, in the **On Balance Volume** navigation family, as: 1 when normalized least-squares slope of previous 5 cumulative OBV observations < 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^on-balance-volume-decreasing-c4840f6fa222e994]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^on-balance-volume-decreasing-c4840f6fa222e994] |
| Historical observations / parameters | cumulative history plus prior 5-row slope[^on-balance-volume-decreasing-c4840f6fa222e994] |
| Publication lag (sessions) | 0[^on-balance-volume-decreasing-c4840f6fa222e994] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^on-balance-volume-decreasing-c4840f6fa222e994]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^on-balance-volume-decreasing-c4840f6fa222e994]
- Distinguish cumulative OBV slope, its ratio to a moving average, and normalized change. Cumulative history and denominator choice affect interpretation.[^on-balance-volume-decreasing-c4840f6fa222e994]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^on-balance-volume-decreasing-c4840f6fa222e994]

## Connections

- [On Balance Volume Decreasing](../entities/on-balance-volume-decreasing.md) — canonical feature documentation.
- [On Balance Volume](../concepts/on-balance-volume.md) — family interpretation and related measurements.
- [On Balance Volume Increasing](on-balance-volume-increasing-819bc7853f9f5b54.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^on-balance-volume-decreasing-c4840f6fa222e994]
- [OBV Change 5D Normalized](obv-change-5d-normalized-346855859db0b4ed.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^on-balance-volume-decreasing-c4840f6fa222e994]
- [OBV to MA20 Ratio](obv-to-ma20-ratio-c2d23566c19a630d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^on-balance-volume-decreasing-c4840f6fa222e994]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^on-balance-volume-decreasing-c4840f6fa222e994]

[^on-balance-volume-decreasing-c4840f6fa222e994]: [Original features/on-balance-volume-decreasing.md](../../raw/on-balance-volume-decreasing-c4840f6fa222e994/features/on-balance-volume-decreasing.md)
<!-- END GENERATED -->

## Human notes

