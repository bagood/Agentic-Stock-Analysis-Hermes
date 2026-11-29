---
type: source
title: ADXR Value — source card
description: 'Reference card for ADXR Value: definition, scale, history, availability, and interpretation.'
source_id: adxr-value-7310afb71cf27aa1
corpus: technical-features
original_path: features/adxr-value.md
raw_file: raw/adxr-value-7310afb71cf27aa1/features/adxr-value.md
content_sha256: c702a30a3df9781dad8fa0a701c0043224c6d1cc8fef498440313eea44381edd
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
- entities/adxr-value.md
concepts:
- concepts/directional-movement-and-adx.md
sources:
- id: adxr-value-7310afb71cf27aa1
  resource: ../../raw/adxr-value-7310afb71cf27aa1/features/adxr-value.md
  title: features/adxr-value.md
---

# ADXR Value — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **ADXR Value**, in the **Directional movement and ADX** navigation family, as: Average directional movement rating[^adxr-value-7310afb71cf27aa1]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | index points[^adxr-value-7310afb71cf27aa1] |
| Historical observations / parameters | 14; recursive smoothing (ADXR also prior ADX)[^adxr-value-7310afb71cf27aa1] |
| Publication lag (sessions) | 0[^adxr-value-7310afb71cf27aa1] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^adxr-value-7310afb71cf27aa1]

## Interpretation notes

- Do not replace ADXR with ADX; they are separately supplied strength measures.[^adxr-value-7310afb71cf27aa1]
- Separate directional balance (Plus versus Minus Directional Index) from trend strength (ADX/ADXR). Strength alone does not specify a rising or falling price trend.[^adxr-value-7310afb71cf27aa1]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^adxr-value-7310afb71cf27aa1]

## Connections

- [ADXR Value](../entities/adxr-value.md) — canonical feature documentation.
- [Directional movement and ADX](../concepts/directional-movement-and-adx.md) — family interpretation and related measurements.
- [ADX Value](adx-value-06f9a3057b3cc4cf.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^adxr-value-7310afb71cf27aa1]
- [ADX Strong Trend](adx-strong-trend-d8897d6d94da8f0c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^adxr-value-7310afb71cf27aa1]
- [Plus Directional Index](plus-directional-index-246752faebab2719.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^adxr-value-7310afb71cf27aa1]
- [Positive Direction](positive-direction-0bcec9338ebe2ab8.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^adxr-value-7310afb71cf27aa1]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^adxr-value-7310afb71cf27aa1]

[^adxr-value-7310afb71cf27aa1]: [Original features/adxr-value.md](../../raw/adxr-value-7310afb71cf27aa1/features/adxr-value.md)
<!-- END GENERATED -->

## Human notes

