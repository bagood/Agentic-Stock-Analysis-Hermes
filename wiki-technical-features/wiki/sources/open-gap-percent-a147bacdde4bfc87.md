---
type: source
title: Open Gap Percent — source card
description: 'Reference card for Open Gap Percent: definition, scale, history, availability, and interpretation.'
source_id: open-gap-percent-a147bacdde4bfc87
corpus: technical-features
original_path: features/open-gap-percent.md
raw_file: raw/open-gap-percent-a147bacdde4bfc87/features/open-gap-percent.md
content_sha256: 55159f2c547258cdf755eb1c2181f58dcd0a794ef381c1e03d2beddb12ede533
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
- entities/open-gap-percent.md
concepts:
- concepts/price-returns-and-momentum.md
sources:
- id: open-gap-percent-a147bacdde4bfc87
  resource: ../../raw/open-gap-percent-a147bacdde4bfc87/features/open-gap-percent.md
  title: features/open-gap-percent.md
---

# Open Gap Percent — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Open Gap Percent**, in the **Price returns and momentum** navigation family, as: (Open-previous Close)/previous Close[^open-gap-percent-a147bacdde4bfc87]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^open-gap-percent-a147bacdde4bfc87] |
| Historical observations / parameters | 2 trading observation(s)[^open-gap-percent-a147bacdde4bfc87] |
| Publication lag (sessions) | 0[^open-gap-percent-a147bacdde4bfc87] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^open-gap-percent-a147bacdde4bfc87]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^open-gap-percent-a147bacdde4bfc87]
- Keep historical returns, opening gaps, intraday moves, and close location separate. A historical lookback does not define a future forecast horizon.[^open-gap-percent-a147bacdde4bfc87]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^open-gap-percent-a147bacdde4bfc87]

## Connections

- [Open Gap Percent](../entities/open-gap-percent.md) — canonical feature documentation.
- [Price returns and momentum](../concepts/price-returns-and-momentum.md) — family interpretation and related measurements.
- [High Low Range Percent](high-low-range-percent-29f68b32f1bf28b2.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^open-gap-percent-a147bacdde4bfc87]
- [Intraday Return Percent](intraday-return-percent-edb4a51db484843f.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^open-gap-percent-a147bacdde4bfc87]
- [Log Return 10D](log-return-10d-c6b6d87cc767ee37.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^open-gap-percent-a147bacdde4bfc87]
- [Price Momentum 20D](price-momentum-20d-b6b17bf6b6b033cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^open-gap-percent-a147bacdde4bfc87]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^open-gap-percent-a147bacdde4bfc87]

[^open-gap-percent-a147bacdde4bfc87]: [Original features/open-gap-percent.md](../../raw/open-gap-percent-a147bacdde4bfc87/features/open-gap-percent.md)
<!-- END GENERATED -->

## Human notes

