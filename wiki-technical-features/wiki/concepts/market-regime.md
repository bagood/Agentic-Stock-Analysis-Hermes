---
type: concept
title: Market regime
description: Feature family with 6 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 7
sources:
- id: choppiness-index-14d-f89f33098a155758
  resource: ../sources/choppiness-index-14d-f89f33098a155758.md
  title: Choppiness Index 14D — source card
- id: hurst-exponent-100d-6f5762ed3ebfcd26
  resource: ../sources/hurst-exponent-100d-6f5762ed3ebfcd26.md
  title: Hurst Exponent 100D — source card
- id: regime-choppy-05978126988f735d
  resource: ../sources/regime-choppy-05978126988f735d.md
  title: Regime Choppy — source card
- id: regime-mean-reverting-8fba8ed0d687df08
  resource: ../sources/regime-mean-reverting-8fba8ed0d687df08.md
  title: Regime Mean Reverting — source card
- id: regime-persistent-fb1b575803eec72c
  resource: ../sources/regime-persistent-fb1b575803eec72c.md
  title: Regime Persistent — source card
- id: regime-trending-0a88e7c9fa2f1051
  resource: ../sources/regime-trending-0a88e7c9fa2f1051.md
  title: Regime Trending — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# Market regime

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Market regime** navigation family used by its explanatory cards.[^choppiness-index-14d-f89f33098a155758] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [Choppiness Index 14D](../entities/choppiness-index-14d.md) | index points 0..100 | 0[^choppiness-index-14d-f89f33098a155758] |
| [Hurst Exponent 100D](../entities/hurst-exponent-100d.md) | dimensionless exponent | 0[^hurst-exponent-100d-6f5762ed3ebfcd26] |
| [Regime Choppy](../entities/regime-choppy.md) | binary 0/1 | 0[^regime-choppy-05978126988f735d] |
| [Regime Mean Reverting](../entities/regime-mean-reverting.md) | binary 0/1 | 0[^regime-mean-reverting-8fba8ed0d687df08] |
| [Regime Persistent](../entities/regime-persistent.md) | binary 0/1 | 0[^regime-persistent-fb1b575803eec72c] |
| [Regime Trending](../entities/regime-trending.md) | binary 0/1 | 0[^regime-trending-0a88e7c9fa2f1051] |

## Interpretation

- Use the catalog thresholds to describe the historical regime. Regime labels do not specify price direction or guarantee that the regime will persist.[^choppiness-index-14d-f89f33098a155758]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^choppiness-index-14d-f89f33098a155758]: [Choppiness Index 14D — source card](../sources/choppiness-index-14d-f89f33098a155758.md)
[^hurst-exponent-100d-6f5762ed3ebfcd26]: [Hurst Exponent 100D — source card](../sources/hurst-exponent-100d-6f5762ed3ebfcd26.md)
[^regime-choppy-05978126988f735d]: [Regime Choppy — source card](../sources/regime-choppy-05978126988f735d.md)
[^regime-mean-reverting-8fba8ed0d687df08]: [Regime Mean Reverting — source card](../sources/regime-mean-reverting-8fba8ed0d687df08.md)
[^regime-persistent-fb1b575803eec72c]: [Regime Persistent — source card](../sources/regime-persistent-fb1b575803eec72c.md)
[^regime-trending-0a88e7c9fa2f1051]: [Regime Trending — source card](../sources/regime-trending-0a88e7c9fa2f1051.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

