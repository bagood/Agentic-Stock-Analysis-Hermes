---
type: source
title: Close to EMA 5D — source card
description: 'Reference card for Close to EMA 5D: definition, scale, history, availability, and interpretation.'
source_id: close-to-ema-5d-5bfad2385d76e1e3
corpus: technical-features
original_path: features/close-to-ema-5d.md
raw_file: raw/close-to-ema-5d-5bfad2385d76e1e3/features/close-to-ema-5d.md
content_sha256: f58ceb1283e6c2009fc963921895a8f9893372031a8904a8500b2bc438f598f8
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
- entities/close-to-ema-5d.md
concepts:
- concepts/moving-average-distance-and-spread.md
sources:
- id: close-to-ema-5d-5bfad2385d76e1e3
  resource: ../../raw/close-to-ema-5d-5bfad2385d76e1e3/features/close-to-ema-5d.md
  title: features/close-to-ema-5d.md
---

# Close to EMA 5D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Close to EMA 5D**, in the **Moving-average distance and spread** navigation family, as: (Close - EMA5) / EMA5[^close-to-ema-5d-5bfad2385d76e1e3]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^close-to-ema-5d-5bfad2385d76e1e3] |
| Historical observations / parameters | EMA(5); recursive history[^close-to-ema-5d-5bfad2385d76e1e3] |
| Publication lag (sessions) | 0[^close-to-ema-5d-5bfad2385d76e1e3] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^close-to-ema-5d-5bfad2385d76e1e3]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^close-to-ema-5d-5bfad2385d76e1e3]
- Use the stated EMA and denominator. Close-to-EMA distance and fast-to-slow EMA spread measure different comparisons.[^close-to-ema-5d-5bfad2385d76e1e3]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^close-to-ema-5d-5bfad2385d76e1e3]

## Connections

- [Close to EMA 5D](../entities/close-to-ema-5d.md) — canonical feature documentation.
- [Moving-average distance and spread](../concepts/moving-average-distance-and-spread.md) — family interpretation and related measurements.
- [Close to EMA 20D](close-to-ema-20d-c227fc99ecbb2b6f.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^close-to-ema-5d-5bfad2385d76e1e3]
- [Close to EMA 50D](close-to-ema-50d-22ac2d3cd6ab2883.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^close-to-ema-5d-5bfad2385d76e1e3]
- [Close to EMA 10D](close-to-ema-10d-32dcecef82584d38.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^close-to-ema-5d-5bfad2385d76e1e3]
- [EMA 5D to 20D Spread](ema-5d-to-20d-spread-664f6a248deb93e8.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^close-to-ema-5d-5bfad2385d76e1e3]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^close-to-ema-5d-5bfad2385d76e1e3]

[^close-to-ema-5d-5bfad2385d76e1e3]: [Original features/close-to-ema-5d.md](../../raw/close-to-ema-5d-5bfad2385d76e1e3/features/close-to-ema-5d.md)
<!-- END GENERATED -->

## Human notes

