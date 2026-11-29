---
type: source
title: ADX Change 5D — source card
description: 'Reference card for ADX Change 5D: definition, scale, history, availability, and interpretation.'
source_id: adx-change-5d-8db35eb6c69eb642
corpus: technical-features
original_path: features/adx-change-5d.md
raw_file: raw/adx-change-5d-8db35eb6c69eb642/features/adx-change-5d.md
content_sha256: 0a4c49963ff9e50e130be9e732767495f13dc7438b0f9ecaa6ea4bdd387556e7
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
- entities/adx-change-5d.md
concepts:
- concepts/directional-movement-and-adx.md
sources:
- id: adx-change-5d-8db35eb6c69eb642
  resource: ../../raw/adx-change-5d-8db35eb6c69eb642/features/adx-change-5d.md
  title: features/adx-change-5d.md
---

# ADX Change 5D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **ADX Change 5D**, in the **Directional movement and ADX** navigation family, as: ADX(t) - ADX(t-5)[^adx-change-5d-8db35eb6c69eb642]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | points[^adx-change-5d-8db35eb6c69eb642] |
| Historical observations / parameters | ADX(14) plus 5-row difference[^adx-change-5d-8db35eb6c69eb642] |
| Publication lag (sessions) | 0[^adx-change-5d-8db35eb6c69eb642] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^adx-change-5d-8db35eb6c69eb642]

## Interpretation notes

- Preserve point units. For subtraction or change features, the sign follows the ordering in the definition and is not a percentage return.[^adx-change-5d-8db35eb6c69eb642]
- Separate directional balance (Plus versus Minus Directional Index) from trend strength (ADX/ADXR). Strength alone does not specify a rising or falling price trend.[^adx-change-5d-8db35eb6c69eb642]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^adx-change-5d-8db35eb6c69eb642]

## Connections

- [ADX Change 5D](../entities/adx-change-5d.md) — canonical feature documentation.
- [Directional movement and ADX](../concepts/directional-movement-and-adx.md) — family interpretation and related measurements.
- [ADX Value](adx-value-06f9a3057b3cc4cf.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^adx-change-5d-8db35eb6c69eb642]
- [ADXR Value](adxr-value-7310afb71cf27aa1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^adx-change-5d-8db35eb6c69eb642]
- [ADX Strong Trend](adx-strong-trend-d8897d6d94da8f0c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^adx-change-5d-8db35eb6c69eb642]
- [Plus Directional Index](plus-directional-index-246752faebab2719.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^adx-change-5d-8db35eb6c69eb642]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^adx-change-5d-8db35eb6c69eb642]

[^adx-change-5d-8db35eb6c69eb642]: [Original features/adx-change-5d.md](../../raw/adx-change-5d-8db35eb6c69eb642/features/adx-change-5d.md)
<!-- END GENERATED -->

## Human notes

