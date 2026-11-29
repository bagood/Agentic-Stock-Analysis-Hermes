---
type: source
title: Price Momentum 5D — source card
description: 'Reference card for Price Momentum 5D: definition, scale, history, availability, and interpretation.'
source_id: price-momentum-5d-9b4c376776d12300
corpus: technical-features
original_path: features/price-momentum-5d.md
raw_file: raw/price-momentum-5d-9b4c376776d12300/features/price-momentum-5d.md
content_sha256: d7f1c6796159b7f0d8666dbfe8bef397e8214b350b140f5342902a678ede7b4c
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
- entities/price-momentum-5d.md
concepts:
- concepts/price-returns-and-momentum.md
sources:
- id: price-momentum-5d-9b4c376776d12300
  resource: ../../raw/price-momentum-5d-9b4c376776d12300/features/price-momentum-5d.md
  title: features/price-momentum-5d.md
---

# Price Momentum 5D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Price Momentum 5D**, in the **Price returns and momentum** navigation family, as: Close(t)/Close(t-5) - 1[^price-momentum-5d-9b4c376776d12300]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal return[^price-momentum-5d-9b4c376776d12300] |
| Historical observations / parameters | 5-row difference[^price-momentum-5d-9b4c376776d12300] |
| Publication lag (sessions) | 0[^price-momentum-5d-9b4c376776d12300] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^price-momentum-5d-9b4c376776d12300]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^price-momentum-5d-9b4c376776d12300]
- Keep historical returns, opening gaps, intraday moves, and close location separate. A historical lookback does not define a future forecast horizon.[^price-momentum-5d-9b4c376776d12300]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^price-momentum-5d-9b4c376776d12300]

## Connections

- [Price Momentum 5D](../entities/price-momentum-5d.md) — canonical feature documentation.
- [Price returns and momentum](../concepts/price-returns-and-momentum.md) — family interpretation and related measurements.
- [Price Momentum 20D](price-momentum-20d-b6b17bf6b6b033cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-momentum-5d-9b4c376776d12300]
- [Price Momentum 10D](price-momentum-10d-e310f00de7c4c61d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-momentum-5d-9b4c376776d12300]
- [Log Return 5D](log-return-5d-f1f7413a7912a5c7.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-momentum-5d-9b4c376776d12300]
- [Log Return 10D](log-return-10d-c6b6d87cc767ee37.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-momentum-5d-9b4c376776d12300]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^price-momentum-5d-9b4c376776d12300]

[^price-momentum-5d-9b4c376776d12300]: [Original features/price-momentum-5d.md](../../raw/price-momentum-5d-9b4c376776d12300/features/price-momentum-5d.md)
<!-- END GENERATED -->

## Human notes

