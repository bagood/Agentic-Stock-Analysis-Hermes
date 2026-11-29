---
type: source
title: Close to EMA 50D — source card
description: 'Reference card for Close to EMA 50D: definition, scale, history, availability, and interpretation.'
source_id: close-to-ema-50d-22ac2d3cd6ab2883
corpus: technical-features
original_path: features/close-to-ema-50d.md
raw_file: raw/close-to-ema-50d-22ac2d3cd6ab2883/features/close-to-ema-50d.md
content_sha256: 68273c318ec8cdcaf71d58d73bc654b37f617ab6e360a6e3d658d5851ddc7ea1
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
- entities/close-to-ema-50d.md
concepts:
- concepts/moving-average-distance-and-spread.md
sources:
- id: close-to-ema-50d-22ac2d3cd6ab2883
  resource: ../../raw/close-to-ema-50d-22ac2d3cd6ab2883/features/close-to-ema-50d.md
  title: features/close-to-ema-50d.md
---

# Close to EMA 50D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Close to EMA 50D**, in the **Moving-average distance and spread** navigation family, as: (Close - EMA50) / EMA50[^close-to-ema-50d-22ac2d3cd6ab2883]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^close-to-ema-50d-22ac2d3cd6ab2883] |
| Historical observations / parameters | EMA(50); recursive history[^close-to-ema-50d-22ac2d3cd6ab2883] |
| Publication lag (sessions) | 0[^close-to-ema-50d-22ac2d3cd6ab2883] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^close-to-ema-50d-22ac2d3cd6ab2883]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^close-to-ema-50d-22ac2d3cd6ab2883]
- Use the stated EMA and denominator. Close-to-EMA distance and fast-to-slow EMA spread measure different comparisons.[^close-to-ema-50d-22ac2d3cd6ab2883]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^close-to-ema-50d-22ac2d3cd6ab2883]

## Connections

- [Close to EMA 50D](../entities/close-to-ema-50d.md) — canonical feature documentation.
- [Moving-average distance and spread](../concepts/moving-average-distance-and-spread.md) — family interpretation and related measurements.
- [EMA 10D to 50D Spread](ema-10d-to-50d-spread-b9ee6c1e45699dfe.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^close-to-ema-50d-22ac2d3cd6ab2883]
- [Close to EMA 20D](close-to-ema-20d-c227fc99ecbb2b6f.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^close-to-ema-50d-22ac2d3cd6ab2883]
- [Close to EMA 5D](close-to-ema-5d-5bfad2385d76e1e3.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^close-to-ema-50d-22ac2d3cd6ab2883]
- [Close to EMA 10D](close-to-ema-10d-32dcecef82584d38.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^close-to-ema-50d-22ac2d3cd6ab2883]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^close-to-ema-50d-22ac2d3cd6ab2883]

[^close-to-ema-50d-22ac2d3cd6ab2883]: [Original features/close-to-ema-50d.md](../../raw/close-to-ema-50d-22ac2d3cd6ab2883/features/close-to-ema-50d.md)
<!-- END GENERATED -->

## Human notes

