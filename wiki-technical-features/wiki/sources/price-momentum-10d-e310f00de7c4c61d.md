---
type: source
title: Price Momentum 10D — source card
description: 'Reference card for Price Momentum 10D: definition, scale, history, availability, and interpretation.'
source_id: price-momentum-10d-e310f00de7c4c61d
corpus: technical-features
original_path: features/price-momentum-10d.md
raw_file: raw/price-momentum-10d-e310f00de7c4c61d/features/price-momentum-10d.md
content_sha256: bb2b86f04cab84c3796c3bbfe7cf029dd7c7424163ec438f3e68bb33d48cb649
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
- entities/price-momentum-10d.md
concepts:
- concepts/price-returns-and-momentum.md
sources:
- id: price-momentum-10d-e310f00de7c4c61d
  resource: ../../raw/price-momentum-10d-e310f00de7c4c61d/features/price-momentum-10d.md
  title: features/price-momentum-10d.md
---

# Price Momentum 10D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Price Momentum 10D**, in the **Price returns and momentum** navigation family, as: Close(t)/Close(t-10) - 1[^price-momentum-10d-e310f00de7c4c61d]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal return[^price-momentum-10d-e310f00de7c4c61d] |
| Historical observations / parameters | 10-row difference[^price-momentum-10d-e310f00de7c4c61d] |
| Publication lag (sessions) | 0[^price-momentum-10d-e310f00de7c4c61d] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^price-momentum-10d-e310f00de7c4c61d]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^price-momentum-10d-e310f00de7c4c61d]
- Keep historical returns, opening gaps, intraday moves, and close location separate. A historical lookback does not define a future forecast horizon.[^price-momentum-10d-e310f00de7c4c61d]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^price-momentum-10d-e310f00de7c4c61d]

## Connections

- [Price Momentum 10D](../entities/price-momentum-10d.md) — canonical feature documentation.
- [Price returns and momentum](../concepts/price-returns-and-momentum.md) — family interpretation and related measurements.
- [Price Momentum 20D](price-momentum-20d-b6b17bf6b6b033cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-momentum-10d-e310f00de7c4c61d]
- [Price Momentum 5D](price-momentum-5d-9b4c376776d12300.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-momentum-10d-e310f00de7c4c61d]
- [Log Return 10D](log-return-10d-c6b6d87cc767ee37.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-momentum-10d-e310f00de7c4c61d]
- [Log Return 3D](log-return-3d-eea0b7c9744947a3.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-momentum-10d-e310f00de7c4c61d]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^price-momentum-10d-e310f00de7c4c61d]

[^price-momentum-10d-e310f00de7c4c61d]: [Original features/price-momentum-10d.md](../../raw/price-momentum-10d-e310f00de7c4c61d/features/price-momentum-10d.md)
<!-- END GENERATED -->

## Human notes

