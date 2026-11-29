---
type: source
title: ADX Value — source card
description: 'Reference card for ADX Value: definition, scale, history, availability, and interpretation.'
source_id: adx-value-06f9a3057b3cc4cf
corpus: technical-features
original_path: features/adx-value.md
raw_file: raw/adx-value-06f9a3057b3cc4cf/features/adx-value.md
content_sha256: 006210afafc6c21aaa4544a072f29d79fec163f08d98881b952224dee97405cd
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
- entities/adx-value.md
concepts:
- concepts/directional-movement-and-adx.md
sources:
- id: adx-value-06f9a3057b3cc4cf
  resource: ../../raw/adx-value-06f9a3057b3cc4cf/features/adx-value.md
  title: features/adx-value.md
---

# ADX Value — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **ADX Value**, in the **Directional movement and ADX** navigation family, as: Average directional movement strength[^adx-value-06f9a3057b3cc4cf]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | index points[^adx-value-06f9a3057b3cc4cf] |
| Historical observations / parameters | 14; recursive smoothing (ADXR also prior ADX)[^adx-value-06f9a3057b3cc4cf] |
| Publication lag (sessions) | 0[^adx-value-06f9a3057b3cc4cf] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^adx-value-06f9a3057b3cc4cf]

## Interpretation notes

- A larger value describes stronger directional movement, not an inherently bullish direction.[^adx-value-06f9a3057b3cc4cf]
- Separate directional balance (Plus versus Minus Directional Index) from trend strength (ADX/ADXR). Strength alone does not specify a rising or falling price trend.[^adx-value-06f9a3057b3cc4cf]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^adx-value-06f9a3057b3cc4cf]

## Connections

- [ADX Value](../entities/adx-value.md) — canonical feature documentation.
- [Directional movement and ADX](../concepts/directional-movement-and-adx.md) — family interpretation and related measurements.
- [ADX Strong Trend](adx-strong-trend-d8897d6d94da8f0c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^adx-value-06f9a3057b3cc4cf]
- [ADX Change 5D](adx-change-5d-8db35eb6c69eb642.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^adx-value-06f9a3057b3cc4cf]
- [ADXR Value](adxr-value-7310afb71cf27aa1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^adx-value-06f9a3057b3cc4cf]
- [Plus Directional Index](plus-directional-index-246752faebab2719.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^adx-value-06f9a3057b3cc4cf]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^adx-value-06f9a3057b3cc4cf]

[^adx-value-06f9a3057b3cc4cf]: [Original features/adx-value.md](../../raw/adx-value-06f9a3057b3cc4cf/features/adx-value.md)
<!-- END GENERATED -->

## Human notes

