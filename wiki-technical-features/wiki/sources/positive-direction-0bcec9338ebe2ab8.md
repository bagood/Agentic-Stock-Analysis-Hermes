---
type: source
title: Positive Direction — source card
description: 'Reference card for Positive Direction: definition, scale, history, availability, and interpretation.'
source_id: positive-direction-0bcec9338ebe2ab8
corpus: technical-features
original_path: features/positive-direction.md
raw_file: raw/positive-direction-0bcec9338ebe2ab8/features/positive-direction.md
content_sha256: 7cc463eebe3b40b2e7ccdef413ba2066c2ad3cc4cd942e94e84db9b4c5891a76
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
- entities/positive-direction.md
concepts:
- concepts/directional-movement-and-adx.md
sources:
- id: positive-direction-0bcec9338ebe2ab8
  resource: ../../raw/positive-direction-0bcec9338ebe2ab8/features/positive-direction.md
  title: features/positive-direction.md
---

# Positive Direction — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Positive Direction**, in the **Directional movement and ADX** navigation family, as: 1 when Plus Directional Index > Minus Directional Index; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^positive-direction-0bcec9338ebe2ab8]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^positive-direction-0bcec9338ebe2ab8] |
| Historical observations / parameters | 14 trading observation(s)[^positive-direction-0bcec9338ebe2ab8] |
| Publication lag (sessions) | 0[^positive-direction-0bcec9338ebe2ab8] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^positive-direction-0bcec9338ebe2ab8]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^positive-direction-0bcec9338ebe2ab8]
- Separate directional balance (Plus versus Minus Directional Index) from trend strength (ADX/ADXR). Strength alone does not specify a rising or falling price trend.[^positive-direction-0bcec9338ebe2ab8]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^positive-direction-0bcec9338ebe2ab8]

## Connections

- [Positive Direction](../entities/positive-direction.md) — canonical feature documentation.
- [Directional movement and ADX](../concepts/directional-movement-and-adx.md) — family interpretation and related measurements.
- [Plus Directional Index](plus-directional-index-246752faebab2719.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^positive-direction-0bcec9338ebe2ab8]
- [Minus Directional Index](minus-directional-index-82706556d4294784.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^positive-direction-0bcec9338ebe2ab8]
- [Directional Index Spread](directional-index-spread-6620e26fa41d240d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^positive-direction-0bcec9338ebe2ab8]
- [ADX Strong Trend](adx-strong-trend-d8897d6d94da8f0c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^positive-direction-0bcec9338ebe2ab8]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^positive-direction-0bcec9338ebe2ab8]

[^positive-direction-0bcec9338ebe2ab8]: [Original features/positive-direction.md](../../raw/positive-direction-0bcec9338ebe2ab8/features/positive-direction.md)
<!-- END GENERATED -->

## Human notes

