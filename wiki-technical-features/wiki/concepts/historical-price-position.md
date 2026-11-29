---
type: concept
title: Historical price position
description: Feature family with 6 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 7
sources:
- id: distance-from-20d-high-a9d00df8a1572229
  resource: ../sources/distance-from-20d-high-a9d00df8a1572229.md
  title: Distance From 20D High — source card
- id: distance-from-20d-low-e46a83ab61725463
  resource: ../sources/distance-from-20d-low-e46a83ab61725463.md
  title: Distance From 20D Low — source card
- id: distance-from-60d-high-fddbebc4f63ea4b5
  resource: ../sources/distance-from-60d-high-fddbebc4f63ea4b5.md
  title: Distance From 60D High — source card
- id: distance-from-60d-low-df4f4c9e39c70bee
  resource: ../sources/distance-from-60d-low-df4f4c9e39c70bee.md
  title: Distance From 60D Low — source card
- id: price-zscore-20d-faf375113dd47eaa
  resource: ../sources/price-zscore-20d-faf375113dd47eaa.md
  title: Price ZScore 20D — source card
- id: price-zscore-60d-69ae0b0af292341e
  resource: ../sources/price-zscore-60d-69ae0b0af292341e.md
  title: Price ZScore 60D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# Historical price position

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Historical price position** navigation family used by its explanatory cards.[^distance-from-20d-high-a9d00df8a1572229] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [Distance From 20D High](../entities/distance-from-20d-high.md) | decimal ratio | 0[^distance-from-20d-high-a9d00df8a1572229] |
| [Distance From 20D Low](../entities/distance-from-20d-low.md) | decimal ratio | 0[^distance-from-20d-low-e46a83ab61725463] |
| [Distance From 60D High](../entities/distance-from-60d-high.md) | decimal ratio | 0[^distance-from-60d-high-fddbebc4f63ea4b5] |
| [Distance From 60D Low](../entities/distance-from-60d-low.md) | decimal ratio | 0[^distance-from-60d-low-df4f4c9e39c70bee] |
| [Price ZScore 20D](../entities/price-zscore-20d.md) | standard deviations | 0[^price-zscore-20d-faf375113dd47eaa] |
| [Price ZScore 60D](../entities/price-zscore-60d.md) | standard deviations | 0[^price-zscore-60d-69ae0b0af292341e] |

## Interpretation

- Use the stated historical extreme or rolling distribution as the reference. Proximity to an extreme or a large z-score alone does not establish a future reversal or breakout.[^distance-from-20d-high-a9d00df8a1572229]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^distance-from-20d-high-a9d00df8a1572229]: [Distance From 20D High — source card](../sources/distance-from-20d-high-a9d00df8a1572229.md)
[^distance-from-20d-low-e46a83ab61725463]: [Distance From 20D Low — source card](../sources/distance-from-20d-low-e46a83ab61725463.md)
[^distance-from-60d-high-fddbebc4f63ea4b5]: [Distance From 60D High — source card](../sources/distance-from-60d-high-fddbebc4f63ea4b5.md)
[^distance-from-60d-low-df4f4c9e39c70bee]: [Distance From 60D Low — source card](../sources/distance-from-60d-low-df4f4c9e39c70bee.md)
[^price-zscore-20d-faf375113dd47eaa]: [Price ZScore 20D — source card](../sources/price-zscore-20d-faf375113dd47eaa.md)
[^price-zscore-60d-69ae0b0af292341e]: [Price ZScore 60D — source card](../sources/price-zscore-60d-69ae0b0af292341e.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

