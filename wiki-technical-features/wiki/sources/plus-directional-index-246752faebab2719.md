---
type: source
title: Plus Directional Index — source card
description: 'Reference card for Plus Directional Index: definition, scale, history, availability, and interpretation.'
source_id: plus-directional-index-246752faebab2719
corpus: technical-features
original_path: features/plus-directional-index.md
raw_file: raw/plus-directional-index-246752faebab2719/features/plus-directional-index.md
content_sha256: 384015a355f1a4fa9c7fd0c73e4fd9289065d0cb18e533d642be323b7a1f9989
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
- entities/plus-directional-index.md
concepts:
- concepts/directional-movement-and-adx.md
sources:
- id: plus-directional-index-246752faebab2719
  resource: ../../raw/plus-directional-index-246752faebab2719/features/plus-directional-index.md
  title: features/plus-directional-index.md
---

# Plus Directional Index — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Plus Directional Index**, in the **Directional movement and ADX** navigation family, as: Positive directional movement index[^plus-directional-index-246752faebab2719]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | index points[^plus-directional-index-246752faebab2719] |
| Historical observations / parameters | 14; recursive smoothing (ADXR also prior ADX)[^plus-directional-index-246752faebab2719] |
| Publication lag (sessions) | 0[^plus-directional-index-246752faebab2719] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^plus-directional-index-246752faebab2719]

## Interpretation notes

- Separate directional balance (Plus versus Minus Directional Index) from trend strength (ADX/ADXR). Strength alone does not specify a rising or falling price trend.[^plus-directional-index-246752faebab2719]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^plus-directional-index-246752faebab2719]

## Connections

- [Plus Directional Index](../entities/plus-directional-index.md) — canonical feature documentation.
- [Directional movement and ADX](../concepts/directional-movement-and-adx.md) — family interpretation and related measurements.
- [Directional Index Spread](directional-index-spread-6620e26fa41d240d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^plus-directional-index-246752faebab2719]
- [Minus Directional Index](minus-directional-index-82706556d4294784.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^plus-directional-index-246752faebab2719]
- [ADX Strong Trend](adx-strong-trend-d8897d6d94da8f0c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^plus-directional-index-246752faebab2719]
- [Positive Direction](positive-direction-0bcec9338ebe2ab8.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^plus-directional-index-246752faebab2719]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^plus-directional-index-246752faebab2719]

[^plus-directional-index-246752faebab2719]: [Original features/plus-directional-index.md](../../raw/plus-directional-index-246752faebab2719/features/plus-directional-index.md)
<!-- END GENERATED -->

## Human notes

