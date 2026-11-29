---
type: source
title: EMA 5D to 20D Spread — source card
description: 'Reference card for EMA 5D to 20D Spread: definition, scale, history, availability, and interpretation.'
source_id: ema-5d-to-20d-spread-664f6a248deb93e8
corpus: technical-features
original_path: features/ema-5d-to-20d-spread.md
raw_file: raw/ema-5d-to-20d-spread-664f6a248deb93e8/features/ema-5d-to-20d-spread.md
content_sha256: 9285b9a308c8b70d3d43ae91f059c6911b7defccb676c963e7a26cfa5a708361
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
- entities/ema-5d-to-20d-spread.md
concepts:
- concepts/moving-average-distance-and-spread.md
sources:
- id: ema-5d-to-20d-spread-664f6a248deb93e8
  resource: ../../raw/ema-5d-to-20d-spread-664f6a248deb93e8/features/ema-5d-to-20d-spread.md
  title: features/ema-5d-to-20d-spread.md
---

# EMA 5D to 20D Spread — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **EMA 5D to 20D Spread**, in the **Moving-average distance and spread** navigation family, as: (EMA5-EMA20)/EMA20[^ema-5d-to-20d-spread-664f6a248deb93e8]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^ema-5d-to-20d-spread-664f6a248deb93e8] |
| Historical observations / parameters | 5/20 EMA; recursive history[^ema-5d-to-20d-spread-664f6a248deb93e8] |
| Publication lag (sessions) | 0[^ema-5d-to-20d-spread-664f6a248deb93e8] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^ema-5d-to-20d-spread-664f6a248deb93e8]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^ema-5d-to-20d-spread-664f6a248deb93e8]
- Use the stated EMA and denominator. Close-to-EMA distance and fast-to-slow EMA spread measure different comparisons.[^ema-5d-to-20d-spread-664f6a248deb93e8]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^ema-5d-to-20d-spread-664f6a248deb93e8]

## Connections

- [EMA 5D to 20D Spread](../entities/ema-5d-to-20d-spread.md) — canonical feature documentation.
- [Moving-average distance and spread](../concepts/moving-average-distance-and-spread.md) — family interpretation and related measurements.
- [EMA 10D to 50D Spread](ema-10d-to-50d-spread-b9ee6c1e45699dfe.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^ema-5d-to-20d-spread-664f6a248deb93e8]
- [Close to EMA 5D](close-to-ema-5d-5bfad2385d76e1e3.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^ema-5d-to-20d-spread-664f6a248deb93e8]
- [Close to EMA 20D](close-to-ema-20d-c227fc99ecbb2b6f.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^ema-5d-to-20d-spread-664f6a248deb93e8]
- [Close to EMA 50D](close-to-ema-50d-22ac2d3cd6ab2883.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^ema-5d-to-20d-spread-664f6a248deb93e8]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^ema-5d-to-20d-spread-664f6a248deb93e8]

[^ema-5d-to-20d-spread-664f6a248deb93e8]: [Original features/ema-5d-to-20d-spread.md](../../raw/ema-5d-to-20d-spread-664f6a248deb93e8/features/ema-5d-to-20d-spread.md)
<!-- END GENERATED -->

## Human notes

