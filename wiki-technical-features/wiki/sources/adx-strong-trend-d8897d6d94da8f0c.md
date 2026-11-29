---
type: source
title: ADX Strong Trend — source card
description: 'Reference card for ADX Strong Trend: definition, scale, history, availability, and interpretation.'
source_id: adx-strong-trend-d8897d6d94da8f0c
corpus: technical-features
original_path: features/adx-strong-trend.md
raw_file: raw/adx-strong-trend-d8897d6d94da8f0c/features/adx-strong-trend.md
content_sha256: 57aa6206801ad4b422f6c4c0a45a82bd27e589148f4c8d1a5b14590e457b2fe8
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
- entities/adx-strong-trend.md
concepts:
- concepts/directional-movement-and-adx.md
sources:
- id: adx-strong-trend-d8897d6d94da8f0c
  resource: ../../raw/adx-strong-trend-d8897d6d94da8f0c/features/adx-strong-trend.md
  title: features/adx-strong-trend.md
---

# ADX Strong Trend — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **ADX Strong Trend**, in the **Directional movement and ADX** navigation family, as: 1 when ADX Value >= 25; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^adx-strong-trend-d8897d6d94da8f0c]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^adx-strong-trend-d8897d6d94da8f0c] |
| Historical observations / parameters | 14 trading observation(s)[^adx-strong-trend-d8897d6d94da8f0c] |
| Publication lag (sessions) | 0[^adx-strong-trend-d8897d6d94da8f0c] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^adx-strong-trend-d8897d6d94da8f0c]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^adx-strong-trend-d8897d6d94da8f0c]
- Separate directional balance (Plus versus Minus Directional Index) from trend strength (ADX/ADXR). Strength alone does not specify a rising or falling price trend.[^adx-strong-trend-d8897d6d94da8f0c]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^adx-strong-trend-d8897d6d94da8f0c]

## Connections

- [ADX Strong Trend](../entities/adx-strong-trend.md) — canonical feature documentation.
- [Directional movement and ADX](../concepts/directional-movement-and-adx.md) — family interpretation and related measurements.
- [ADX Value](adx-value-06f9a3057b3cc4cf.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^adx-strong-trend-d8897d6d94da8f0c]
- [Positive Direction](positive-direction-0bcec9338ebe2ab8.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^adx-strong-trend-d8897d6d94da8f0c]
- [ADX Change 5D](adx-change-5d-8db35eb6c69eb642.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^adx-strong-trend-d8897d6d94da8f0c]
- [Plus Directional Index](plus-directional-index-246752faebab2719.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^adx-strong-trend-d8897d6d94da8f0c]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^adx-strong-trend-d8897d6d94da8f0c]

[^adx-strong-trend-d8897d6d94da8f0c]: [Original features/adx-strong-trend.md](../../raw/adx-strong-trend-d8897d6d94da8f0c/features/adx-strong-trend.md)
<!-- END GENERATED -->

## Human notes

