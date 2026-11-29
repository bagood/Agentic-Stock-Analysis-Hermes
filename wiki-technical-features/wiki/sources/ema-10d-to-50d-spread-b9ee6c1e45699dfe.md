---
type: source
title: EMA 10D to 50D Spread — source card
description: 'Reference card for EMA 10D to 50D Spread: definition, scale, history, availability, and interpretation.'
source_id: ema-10d-to-50d-spread-b9ee6c1e45699dfe
corpus: technical-features
original_path: features/ema-10d-to-50d-spread.md
raw_file: raw/ema-10d-to-50d-spread-b9ee6c1e45699dfe/features/ema-10d-to-50d-spread.md
content_sha256: 37e7b13f583bc14415b3e80e724ba3a44d465c2b953edd8a20c60adf9d04fcb2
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
- entities/ema-10d-to-50d-spread.md
concepts:
- concepts/moving-average-distance-and-spread.md
sources:
- id: ema-10d-to-50d-spread-b9ee6c1e45699dfe
  resource: ../../raw/ema-10d-to-50d-spread-b9ee6c1e45699dfe/features/ema-10d-to-50d-spread.md
  title: features/ema-10d-to-50d-spread.md
---

# EMA 10D to 50D Spread — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **EMA 10D to 50D Spread**, in the **Moving-average distance and spread** navigation family, as: (EMA10-EMA50)/EMA50[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^ema-10d-to-50d-spread-b9ee6c1e45699dfe] |
| Historical observations / parameters | 10/50 EMA; recursive history[^ema-10d-to-50d-spread-b9ee6c1e45699dfe] |
| Publication lag (sessions) | 0[^ema-10d-to-50d-spread-b9ee6c1e45699dfe] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]
- Use the stated EMA and denominator. Close-to-EMA distance and fast-to-slow EMA spread measure different comparisons.[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]

## Connections

- [EMA 10D to 50D Spread](../entities/ema-10d-to-50d-spread.md) — canonical feature documentation.
- [Moving-average distance and spread](../concepts/moving-average-distance-and-spread.md) — family interpretation and related measurements.
- [Close to EMA 50D](close-to-ema-50d-22ac2d3cd6ab2883.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]
- [EMA 5D to 20D Spread](ema-5d-to-20d-spread-664f6a248deb93e8.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]
- [Close to EMA 10D](close-to-ema-10d-32dcecef82584d38.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]
- [Close to EMA 20D](close-to-ema-20d-c227fc99ecbb2b6f.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]

[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]: [Original features/ema-10d-to-50d-spread.md](../../raw/ema-10d-to-50d-spread-b9ee6c1e45699dfe/features/ema-10d-to-50d-spread.md)
<!-- END GENERATED -->

## Human notes

