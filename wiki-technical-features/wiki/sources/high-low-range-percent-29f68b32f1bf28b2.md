---
type: source
title: High Low Range Percent — source card
description: 'Reference card for High Low Range Percent: definition, scale, history, availability, and interpretation.'
source_id: high-low-range-percent-29f68b32f1bf28b2
corpus: technical-features
original_path: features/high-low-range-percent.md
raw_file: raw/high-low-range-percent-29f68b32f1bf28b2/features/high-low-range-percent.md
content_sha256: dbf672bdf21a125cb63c4abb084ef8e459f8769b8dbf239360c87bfccefaf87f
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
- entities/high-low-range-percent.md
concepts:
- concepts/price-returns-and-momentum.md
sources:
- id: high-low-range-percent-29f68b32f1bf28b2
  resource: ../../raw/high-low-range-percent-29f68b32f1bf28b2/features/high-low-range-percent.md
  title: features/high-low-range-percent.md
---

# High Low Range Percent — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **High Low Range Percent**, in the **Price returns and momentum** navigation family, as: (High-Low)/Close[^high-low-range-percent-29f68b32f1bf28b2]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^high-low-range-percent-29f68b32f1bf28b2] |
| Historical observations / parameters | 1 trading observation(s)[^high-low-range-percent-29f68b32f1bf28b2] |
| Publication lag (sessions) | 0[^high-low-range-percent-29f68b32f1bf28b2] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^high-low-range-percent-29f68b32f1bf28b2]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^high-low-range-percent-29f68b32f1bf28b2]
- Keep historical returns, opening gaps, intraday moves, and close location separate. A historical lookback does not define a future forecast horizon.[^high-low-range-percent-29f68b32f1bf28b2]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^high-low-range-percent-29f68b32f1bf28b2]

## Connections

- [High Low Range Percent](../entities/high-low-range-percent.md) — canonical feature documentation.
- [Price returns and momentum](../concepts/price-returns-and-momentum.md) — family interpretation and related measurements.
- [Intraday Return Percent](intraday-return-percent-edb4a51db484843f.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^high-low-range-percent-29f68b32f1bf28b2]
- [Open Gap Percent](open-gap-percent-a147bacdde4bfc87.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^high-low-range-percent-29f68b32f1bf28b2]
- [Log Return 10D](log-return-10d-c6b6d87cc767ee37.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^high-low-range-percent-29f68b32f1bf28b2]
- [Price Momentum 20D](price-momentum-20d-b6b17bf6b6b033cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^high-low-range-percent-29f68b32f1bf28b2]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^high-low-range-percent-29f68b32f1bf28b2]

[^high-low-range-percent-29f68b32f1bf28b2]: [Original features/high-low-range-percent.md](../../raw/high-low-range-percent-29f68b32f1bf28b2/features/high-low-range-percent.md)
<!-- END GENERATED -->

## Human notes

