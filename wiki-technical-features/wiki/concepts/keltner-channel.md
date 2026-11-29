---
type: concept
title: Keltner channel
description: Feature family with 6 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 7
sources:
- id: keltner-overbought-865e14d5775f9db9
  resource: ../sources/keltner-overbought-865e14d5775f9db9.md
  title: Keltner Overbought — source card
- id: keltner-oversold-664ff7487bbe20ac
  resource: ../sources/keltner-oversold-664ff7487bbe20ac.md
  title: Keltner Oversold — source card
- id: keltner-percent-b-8078b869e557a5c0
  resource: ../sources/keltner-percent-b-8078b869e557a5c0.md
  title: Keltner Percent B — source card
- id: keltner-width-a428a53794cb52b8
  resource: ../sources/keltner-width-a428a53794cb52b8.md
  title: Keltner Width — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
- id: width-keltner-decreasing-f2aa406bdd08574c
  resource: ../sources/width-keltner-decreasing-f2aa406bdd08574c.md
  title: Width Keltner Decreasing — source card
- id: width-keltner-increasing-6aa69f914e635d11
  resource: ../sources/width-keltner-increasing-6aa69f914e635d11.md
  title: Width Keltner Increasing — source card
---

# Keltner channel

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Keltner channel** navigation family used by its explanatory cards.[^keltner-overbought-865e14d5775f9db9] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [Keltner Overbought](../entities/keltner-overbought.md) | binary 0/1 | 0[^keltner-overbought-865e14d5775f9db9] |
| [Keltner Oversold](../entities/keltner-oversold.md) | binary 0/1 | 0[^keltner-oversold-664ff7487bbe20ac] |
| [Keltner Percent B](../entities/keltner-percent-b.md) | dimensionless ratio; may be outside 0..1 | 0[^keltner-percent-b-8078b869e557a5c0] |
| [Keltner Width](../entities/keltner-width.md) | decimal ratio | 0[^keltner-width-a428a53794cb52b8] |
| [Width Keltner Decreasing](../entities/width-keltner-decreasing.md) | binary 0/1 | 0[^width-keltner-decreasing-f2aa406bdd08574c] |
| [Width Keltner Increasing](../entities/width-keltner-increasing.md) | binary 0/1 | 0[^width-keltner-increasing-6aa69f914e635d11] |

## Interpretation

- The label records the stated threshold or band condition. It does not guarantee a reversal or supply a trade instruction.[^keltner-overbought-865e14d5775f9db9]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^keltner-overbought-865e14d5775f9db9]
- 0 means Close is at the lower band; 1 means it is at the upper band. Values below 0 or above 1 are allowed; do not clamp them or confuse this scale with oscillator points.[^keltner-percent-b-8078b869e557a5c0]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^keltner-overbought-865e14d5775f9db9]: [Keltner Overbought — source card](../sources/keltner-overbought-865e14d5775f9db9.md)
[^keltner-oversold-664ff7487bbe20ac]: [Keltner Oversold — source card](../sources/keltner-oversold-664ff7487bbe20ac.md)
[^keltner-percent-b-8078b869e557a5c0]: [Keltner Percent B — source card](../sources/keltner-percent-b-8078b869e557a5c0.md)
[^keltner-width-a428a53794cb52b8]: [Keltner Width — source card](../sources/keltner-width-a428a53794cb52b8.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
[^width-keltner-decreasing-f2aa406bdd08574c]: [Width Keltner Decreasing — source card](../sources/width-keltner-decreasing-f2aa406bdd08574c.md)
[^width-keltner-increasing-6aa69f914e635d11]: [Width Keltner Increasing — source card](../sources/width-keltner-increasing-6aa69f914e635d11.md)
<!-- END GENERATED -->

## Human notes

