---
type: source
title: Price Momentum 20D — source card
description: 'Reference card for Price Momentum 20D: definition, scale, history, availability, and interpretation.'
source_id: price-momentum-20d-b6b17bf6b6b033cc
corpus: technical-features
original_path: features/price-momentum-20d.md
raw_file: raw/price-momentum-20d-b6b17bf6b6b033cc/features/price-momentum-20d.md
content_sha256: 8553fc3c39120d237e329b581c7135ea5aa117d276062147ef74b0cf6ea9cda5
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
- entities/price-momentum-20d.md
concepts:
- concepts/price-returns-and-momentum.md
sources:
- id: price-momentum-20d-b6b17bf6b6b033cc
  resource: ../../raw/price-momentum-20d-b6b17bf6b6b033cc/features/price-momentum-20d.md
  title: features/price-momentum-20d.md
---

# Price Momentum 20D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Price Momentum 20D**, in the **Price returns and momentum** navigation family, as: Close(t)/Close(t-20) - 1[^price-momentum-20d-b6b17bf6b6b033cc]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal return[^price-momentum-20d-b6b17bf6b6b033cc] |
| Historical observations / parameters | 20-row difference[^price-momentum-20d-b6b17bf6b6b033cc] |
| Publication lag (sessions) | 0[^price-momentum-20d-b6b17bf6b6b033cc] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^price-momentum-20d-b6b17bf6b6b033cc]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^price-momentum-20d-b6b17bf6b6b033cc]
- Keep historical returns, opening gaps, intraday moves, and close location separate. A historical lookback does not define a future forecast horizon.[^price-momentum-20d-b6b17bf6b6b033cc]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^price-momentum-20d-b6b17bf6b6b033cc]

## Connections

- [Price Momentum 20D](../entities/price-momentum-20d.md) — canonical feature documentation.
- [Price returns and momentum](../concepts/price-returns-and-momentum.md) — family interpretation and related measurements.
- [Price Momentum 10D](price-momentum-10d-e310f00de7c4c61d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-momentum-20d-b6b17bf6b6b033cc]
- [Price Momentum 5D](price-momentum-5d-9b4c376776d12300.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-momentum-20d-b6b17bf6b6b033cc]
- [Log Return 20D](log-return-20d-cfab14a1a03cc63a.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-momentum-20d-b6b17bf6b6b033cc]
- [Log Return 10D](log-return-10d-c6b6d87cc767ee37.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-momentum-20d-b6b17bf6b6b033cc]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^price-momentum-20d-b6b17bf6b6b033cc]

[^price-momentum-20d-b6b17bf6b6b033cc]: [Original features/price-momentum-20d.md](../../raw/price-momentum-20d-b6b17bf6b6b033cc/features/price-momentum-20d.md)
<!-- END GENERATED -->

## Human notes

