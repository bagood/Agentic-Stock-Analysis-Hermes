---
type: source
title: Minus Directional Index — source card
description: 'Reference card for Minus Directional Index: definition, scale, history, availability, and interpretation.'
source_id: minus-directional-index-82706556d4294784
corpus: technical-features
original_path: features/minus-directional-index.md
raw_file: raw/minus-directional-index-82706556d4294784/features/minus-directional-index.md
content_sha256: 26cca41ab3180f8658c8a24221175e218951e6c2c6a2e587566d450d4658efac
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
- entities/minus-directional-index.md
concepts:
- concepts/directional-movement-and-adx.md
sources:
- id: minus-directional-index-82706556d4294784
  resource: ../../raw/minus-directional-index-82706556d4294784/features/minus-directional-index.md
  title: features/minus-directional-index.md
---

# Minus Directional Index — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Minus Directional Index**, in the **Directional movement and ADX** navigation family, as: Negative directional movement index[^minus-directional-index-82706556d4294784]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | index points[^minus-directional-index-82706556d4294784] |
| Historical observations / parameters | 14; recursive smoothing (ADXR also prior ADX)[^minus-directional-index-82706556d4294784] |
| Publication lag (sessions) | 0[^minus-directional-index-82706556d4294784] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^minus-directional-index-82706556d4294784]

## Interpretation notes

- Separate directional balance (Plus versus Minus Directional Index) from trend strength (ADX/ADXR). Strength alone does not specify a rising or falling price trend.[^minus-directional-index-82706556d4294784]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^minus-directional-index-82706556d4294784]

## Connections

- [Minus Directional Index](../entities/minus-directional-index.md) — canonical feature documentation.
- [Directional movement and ADX](../concepts/directional-movement-and-adx.md) — family interpretation and related measurements.
- [Plus Directional Index](plus-directional-index-246752faebab2719.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^minus-directional-index-82706556d4294784]
- [Directional Index Spread](directional-index-spread-6620e26fa41d240d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^minus-directional-index-82706556d4294784]
- [ADX Strong Trend](adx-strong-trend-d8897d6d94da8f0c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^minus-directional-index-82706556d4294784]
- [Positive Direction](positive-direction-0bcec9338ebe2ab8.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^minus-directional-index-82706556d4294784]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^minus-directional-index-82706556d4294784]

[^minus-directional-index-82706556d4294784]: [Original features/minus-directional-index.md](../../raw/minus-directional-index-82706556d4294784/features/minus-directional-index.md)
<!-- END GENERATED -->

## Human notes

