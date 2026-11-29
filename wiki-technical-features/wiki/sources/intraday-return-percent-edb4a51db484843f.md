---
type: source
title: Intraday Return Percent — source card
description: 'Reference card for Intraday Return Percent: definition, scale, history, availability, and interpretation.'
source_id: intraday-return-percent-edb4a51db484843f
corpus: technical-features
original_path: features/intraday-return-percent.md
raw_file: raw/intraday-return-percent-edb4a51db484843f/features/intraday-return-percent.md
content_sha256: 9fdc33e7bf8fc8d86bb1db8a311d75e6a10f661fbe0c63a33957f6c8fd9a5ab7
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
- entities/intraday-return-percent.md
concepts:
- concepts/price-returns-and-momentum.md
sources:
- id: intraday-return-percent-edb4a51db484843f
  resource: ../../raw/intraday-return-percent-edb4a51db484843f/features/intraday-return-percent.md
  title: features/intraday-return-percent.md
---

# Intraday Return Percent — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Intraday Return Percent**, in the **Price returns and momentum** navigation family, as: (Close-Open)/Open[^intraday-return-percent-edb4a51db484843f]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^intraday-return-percent-edb4a51db484843f] |
| Historical observations / parameters | 1 trading observation(s)[^intraday-return-percent-edb4a51db484843f] |
| Publication lag (sessions) | 0[^intraday-return-percent-edb4a51db484843f] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^intraday-return-percent-edb4a51db484843f]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^intraday-return-percent-edb4a51db484843f]
- Keep historical returns, opening gaps, intraday moves, and close location separate. A historical lookback does not define a future forecast horizon.[^intraday-return-percent-edb4a51db484843f]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^intraday-return-percent-edb4a51db484843f]

## Connections

- [Intraday Return Percent](../entities/intraday-return-percent.md) — canonical feature documentation.
- [Price returns and momentum](../concepts/price-returns-and-momentum.md) — family interpretation and related measurements.
- [Log Return 10D](log-return-10d-c6b6d87cc767ee37.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^intraday-return-percent-edb4a51db484843f]
- [Log Return 3D](log-return-3d-eea0b7c9744947a3.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^intraday-return-percent-edb4a51db484843f]
- [Log Return 1D](log-return-1d-7cb66530802f3b1c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^intraday-return-percent-edb4a51db484843f]
- [Log Return 5D](log-return-5d-f1f7413a7912a5c7.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^intraday-return-percent-edb4a51db484843f]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^intraday-return-percent-edb4a51db484843f]

[^intraday-return-percent-edb4a51db484843f]: [Original features/intraday-return-percent.md](../../raw/intraday-return-percent-edb4a51db484843f/features/intraday-return-percent.md)
<!-- END GENERATED -->

## Human notes

