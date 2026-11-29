---
type: source
title: Directional Index Spread — source card
description: 'Reference card for Directional Index Spread: definition, scale, history, availability, and interpretation.'
source_id: directional-index-spread-6620e26fa41d240d
corpus: technical-features
original_path: features/directional-index-spread.md
raw_file: raw/directional-index-spread-6620e26fa41d240d/features/directional-index-spread.md
content_sha256: b6a9f81fea16441c3c2e259b5112d1b979a725c1962229cf70af7863719c2be3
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
- entities/directional-index-spread.md
concepts:
- concepts/directional-movement-and-adx.md
sources:
- id: directional-index-spread-6620e26fa41d240d
  resource: ../../raw/directional-index-spread-6620e26fa41d240d/features/directional-index-spread.md
  title: features/directional-index-spread.md
---

# Directional Index Spread — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Directional Index Spread**, in the **Directional movement and ADX** navigation family, as: Plus Directional Index - Minus Directional Index[^directional-index-spread-6620e26fa41d240d]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | points[^directional-index-spread-6620e26fa41d240d] |
| Historical observations / parameters | 14 trading observation(s)[^directional-index-spread-6620e26fa41d240d] |
| Publication lag (sessions) | 0[^directional-index-spread-6620e26fa41d240d] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^directional-index-spread-6620e26fa41d240d]

## Interpretation notes

- Preserve point units. For subtraction or change features, the sign follows the ordering in the definition and is not a percentage return.[^directional-index-spread-6620e26fa41d240d]
- Separate directional balance (Plus versus Minus Directional Index) from trend strength (ADX/ADXR). Strength alone does not specify a rising or falling price trend.[^directional-index-spread-6620e26fa41d240d]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^directional-index-spread-6620e26fa41d240d]

## Connections

- [Directional Index Spread](../entities/directional-index-spread.md) — canonical feature documentation.
- [Directional movement and ADX](../concepts/directional-movement-and-adx.md) — family interpretation and related measurements.
- [Plus Directional Index](plus-directional-index-246752faebab2719.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^directional-index-spread-6620e26fa41d240d]
- [Minus Directional Index](minus-directional-index-82706556d4294784.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^directional-index-spread-6620e26fa41d240d]
- [ADX Strong Trend](adx-strong-trend-d8897d6d94da8f0c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^directional-index-spread-6620e26fa41d240d]
- [Positive Direction](positive-direction-0bcec9338ebe2ab8.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^directional-index-spread-6620e26fa41d240d]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^directional-index-spread-6620e26fa41d240d]

[^directional-index-spread-6620e26fa41d240d]: [Original features/directional-index-spread.md](../../raw/directional-index-spread-6620e26fa41d240d/features/directional-index-spread.md)
<!-- END GENERATED -->

## Human notes

