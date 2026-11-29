---
type: source
title: Close to EMA 10D — source card
description: 'Reference card for Close to EMA 10D: definition, scale, history, availability, and interpretation.'
source_id: close-to-ema-10d-32dcecef82584d38
corpus: technical-features
original_path: features/close-to-ema-10d.md
raw_file: raw/close-to-ema-10d-32dcecef82584d38/features/close-to-ema-10d.md
content_sha256: 8b6b6154ec31c7612acd8a6c00235a87db1f54b14d267e04ade737b0fb6a32c4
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
- entities/close-to-ema-10d.md
concepts:
- concepts/moving-average-distance-and-spread.md
sources:
- id: close-to-ema-10d-32dcecef82584d38
  resource: ../../raw/close-to-ema-10d-32dcecef82584d38/features/close-to-ema-10d.md
  title: features/close-to-ema-10d.md
---

# Close to EMA 10D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Close to EMA 10D**, in the **Moving-average distance and spread** navigation family, as: (Close - EMA10) / EMA10[^close-to-ema-10d-32dcecef82584d38]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^close-to-ema-10d-32dcecef82584d38] |
| Historical observations / parameters | EMA(10); recursive history[^close-to-ema-10d-32dcecef82584d38] |
| Publication lag (sessions) | 0[^close-to-ema-10d-32dcecef82584d38] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^close-to-ema-10d-32dcecef82584d38]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^close-to-ema-10d-32dcecef82584d38]
- Use the stated EMA and denominator. Close-to-EMA distance and fast-to-slow EMA spread measure different comparisons.[^close-to-ema-10d-32dcecef82584d38]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^close-to-ema-10d-32dcecef82584d38]

## Connections

- [Close to EMA 10D](../entities/close-to-ema-10d.md) — canonical feature documentation.
- [Moving-average distance and spread](../concepts/moving-average-distance-and-spread.md) — family interpretation and related measurements.
- [Close to EMA 20D](close-to-ema-20d-c227fc99ecbb2b6f.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^close-to-ema-10d-32dcecef82584d38]
- [Close to EMA 5D](close-to-ema-5d-5bfad2385d76e1e3.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^close-to-ema-10d-32dcecef82584d38]
- [Close to EMA 50D](close-to-ema-50d-22ac2d3cd6ab2883.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^close-to-ema-10d-32dcecef82584d38]
- [EMA 10D to 50D Spread](ema-10d-to-50d-spread-b9ee6c1e45699dfe.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^close-to-ema-10d-32dcecef82584d38]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^close-to-ema-10d-32dcecef82584d38]

[^close-to-ema-10d-32dcecef82584d38]: [Original features/close-to-ema-10d.md](../../raw/close-to-ema-10d-32dcecef82584d38/features/close-to-ema-10d.md)
<!-- END GENERATED -->

## Human notes

