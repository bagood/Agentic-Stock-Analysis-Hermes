---
type: concept
title: Price returns and momentum
description: Feature family with 12 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 13
sources:
- id: close-location-value-e7f6b49996fe0329
  resource: ../sources/close-location-value-e7f6b49996fe0329.md
  title: Close Location Value — source card
- id: high-low-range-percent-29f68b32f1bf28b2
  resource: ../sources/high-low-range-percent-29f68b32f1bf28b2.md
  title: High Low Range Percent — source card
- id: intraday-return-percent-edb4a51db484843f
  resource: ../sources/intraday-return-percent-edb4a51db484843f.md
  title: Intraday Return Percent — source card
- id: log-return-10d-c6b6d87cc767ee37
  resource: ../sources/log-return-10d-c6b6d87cc767ee37.md
  title: Log Return 10D — source card
- id: log-return-1d-7cb66530802f3b1c
  resource: ../sources/log-return-1d-7cb66530802f3b1c.md
  title: Log Return 1D — source card
- id: log-return-20d-cfab14a1a03cc63a
  resource: ../sources/log-return-20d-cfab14a1a03cc63a.md
  title: Log Return 20D — source card
- id: log-return-3d-eea0b7c9744947a3
  resource: ../sources/log-return-3d-eea0b7c9744947a3.md
  title: Log Return 3D — source card
- id: log-return-5d-f1f7413a7912a5c7
  resource: ../sources/log-return-5d-f1f7413a7912a5c7.md
  title: Log Return 5D — source card
- id: open-gap-percent-a147bacdde4bfc87
  resource: ../sources/open-gap-percent-a147bacdde4bfc87.md
  title: Open Gap Percent — source card
- id: price-momentum-10d-e310f00de7c4c61d
  resource: ../sources/price-momentum-10d-e310f00de7c4c61d.md
  title: Price Momentum 10D — source card
- id: price-momentum-20d-b6b17bf6b6b033cc
  resource: ../sources/price-momentum-20d-b6b17bf6b6b033cc.md
  title: Price Momentum 20D — source card
- id: price-momentum-5d-9b4c376776d12300
  resource: ../sources/price-momentum-5d-9b4c376776d12300.md
  title: Price Momentum 5D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# Price returns and momentum

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Price returns and momentum** navigation family used by its explanatory cards.[^close-location-value-e7f6b49996fe0329] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [Close Location Value](../entities/close-location-value.md) | dimensionless; usually -1..1 | 0[^close-location-value-e7f6b49996fe0329] |
| [High Low Range Percent](../entities/high-low-range-percent.md) | decimal ratio | 0[^high-low-range-percent-29f68b32f1bf28b2] |
| [Intraday Return Percent](../entities/intraday-return-percent.md) | decimal ratio | 0[^intraday-return-percent-edb4a51db484843f] |
| [Log Return 10D](../entities/log-return-10d.md) | natural-log return | 0[^log-return-10d-c6b6d87cc767ee37] |
| [Log Return 1D](../entities/log-return-1d.md) | natural-log return | 0[^log-return-1d-7cb66530802f3b1c] |
| [Log Return 20D](../entities/log-return-20d.md) | natural-log return | 0[^log-return-20d-cfab14a1a03cc63a] |
| [Log Return 3D](../entities/log-return-3d.md) | natural-log return | 0[^log-return-3d-eea0b7c9744947a3] |
| [Log Return 5D](../entities/log-return-5d.md) | natural-log return | 0[^log-return-5d-f1f7413a7912a5c7] |
| [Open Gap Percent](../entities/open-gap-percent.md) | decimal ratio | 0[^open-gap-percent-a147bacdde4bfc87] |
| [Price Momentum 10D](../entities/price-momentum-10d.md) | decimal return | 0[^price-momentum-10d-e310f00de7c4c61d] |
| [Price Momentum 20D](../entities/price-momentum-20d.md) | decimal return | 0[^price-momentum-20d-b6b17bf6b6b033cc] |
| [Price Momentum 5D](../entities/price-momentum-5d.md) | decimal return | 0[^price-momentum-5d-9b4c376776d12300] |

## Interpretation

- With a nonzero session range, +1 places Close at High, -1 at Low, and 0 at the midpoint. A zero range leaves the denominator unavailable.[^close-location-value-e7f6b49996fe0329]
- Keep historical returns, opening gaps, intraday moves, and close location separate. A historical lookback does not define a future forecast horizon.[^close-location-value-e7f6b49996fe0329]
- This is a log return. If a simple percentage return is needed, use 100 * (exp(value) - 1); do not relabel the raw value as an exact simple return.[^log-return-10d-c6b6d87cc767ee37]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^close-location-value-e7f6b49996fe0329]: [Close Location Value — source card](../sources/close-location-value-e7f6b49996fe0329.md)
[^high-low-range-percent-29f68b32f1bf28b2]: [High Low Range Percent — source card](../sources/high-low-range-percent-29f68b32f1bf28b2.md)
[^intraday-return-percent-edb4a51db484843f]: [Intraday Return Percent — source card](../sources/intraday-return-percent-edb4a51db484843f.md)
[^log-return-10d-c6b6d87cc767ee37]: [Log Return 10D — source card](../sources/log-return-10d-c6b6d87cc767ee37.md)
[^log-return-1d-7cb66530802f3b1c]: [Log Return 1D — source card](../sources/log-return-1d-7cb66530802f3b1c.md)
[^log-return-20d-cfab14a1a03cc63a]: [Log Return 20D — source card](../sources/log-return-20d-cfab14a1a03cc63a.md)
[^log-return-3d-eea0b7c9744947a3]: [Log Return 3D — source card](../sources/log-return-3d-eea0b7c9744947a3.md)
[^log-return-5d-f1f7413a7912a5c7]: [Log Return 5D — source card](../sources/log-return-5d-f1f7413a7912a5c7.md)
[^open-gap-percent-a147bacdde4bfc87]: [Open Gap Percent — source card](../sources/open-gap-percent-a147bacdde4bfc87.md)
[^price-momentum-10d-e310f00de7c4c61d]: [Price Momentum 10D — source card](../sources/price-momentum-10d-e310f00de7c4c61d.md)
[^price-momentum-20d-b6b17bf6b6b033cc]: [Price Momentum 20D — source card](../sources/price-momentum-20d-b6b17bf6b6b033cc.md)
[^price-momentum-5d-9b4c376776d12300]: [Price Momentum 5D — source card](../sources/price-momentum-5d-9b4c376776d12300.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

