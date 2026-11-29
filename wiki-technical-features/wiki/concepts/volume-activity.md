---
type: concept
title: Volume activity
description: Feature family with 10 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 11
sources:
- id: dollar-volume-ratio-20d-7d0cc0bf704800f4
  resource: ../sources/dollar-volume-ratio-20d-7d0cc0bf704800f4.md
  title: Dollar Volume Ratio 20D — source card
- id: price-volume-divergence-20d-479884a35beae7b4
  resource: ../sources/price-volume-divergence-20d-479884a35beae7b4.md
  title: Price Volume Divergence 20D — source card
- id: return-volume-correlation-20d-8d61638a384656e3
  resource: ../sources/return-volume-correlation-20d-8d61638a384656e3.md
  title: Return Volume Correlation 20D — source card
- id: return-volume-correlation-60d-901b1cfd2fd2789b
  resource: ../sources/return-volume-correlation-60d-901b1cfd2fd2789b.md
  title: Return Volume Correlation 60D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
- id: up-volume-share-20d-fc89bd6456b20391
  resource: ../sources/up-volume-share-20d-fc89bd6456b20391.md
  title: Up Volume Share 20D — source card
- id: volume-change-1d-698355a5148f6480
  resource: ../sources/volume-change-1d-698355a5148f6480.md
  title: Volume Change 1D — source card
- id: volume-change-5d-3bff3ce5f26118c6
  resource: ../sources/volume-change-5d-3bff3ce5f26118c6.md
  title: Volume Change 5D — source card
- id: volume-ratio-20d-942e0d7ead3779d9
  resource: ../sources/volume-ratio-20d-942e0d7ead3779d9.md
  title: Volume Ratio 20D — source card
- id: volume-zscore-20d-e673609330670838
  resource: ../sources/volume-zscore-20d-e673609330670838.md
  title: Volume ZScore 20D — source card
- id: volume-zscore-60d-ce10f581504fc905
  resource: ../sources/volume-zscore-60d-ce10f581504fc905.md
  title: Volume ZScore 60D — source card
---

# Volume activity

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Volume activity** navigation family used by its explanatory cards.[^dollar-volume-ratio-20d-7d0cc0bf704800f4] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [Dollar Volume Ratio 20D](../entities/dollar-volume-ratio-20d.md) | dimensionless ratio | 0[^dollar-volume-ratio-20d-7d0cc0bf704800f4] |
| [Price Volume Divergence 20D](../entities/price-volume-divergence-20d.md) | log return times standard deviations | 0[^price-volume-divergence-20d-479884a35beae7b4] |
| [Return Volume Correlation 20D](../entities/return-volume-correlation-20d.md) | correlation -1..1 | 0[^return-volume-correlation-20d-8d61638a384656e3] |
| [Return Volume Correlation 60D](../entities/return-volume-correlation-60d.md) | correlation -1..1 | 0[^return-volume-correlation-60d-901b1cfd2fd2789b] |
| [Up Volume Share 20D](../entities/up-volume-share-20d.md) | fraction 0..1 | 0[^up-volume-share-20d-fc89bd6456b20391] |
| [Volume Change 1D](../entities/volume-change-1d.md) | decimal ratio | 0[^volume-change-1d-698355a5148f6480] |
| [Volume Change 5D](../entities/volume-change-5d.md) | decimal ratio | 0[^volume-change-5d-3bff3ce5f26118c6] |
| [Volume Ratio 20D](../entities/volume-ratio-20d.md) | dimensionless ratio | 0[^volume-ratio-20d-942e0d7ead3779d9] |
| [Volume ZScore 20D](../entities/volume-zscore-20d.md) | standard deviations | 0[^volume-zscore-20d-e673609330670838] |
| [Volume ZScore 60D](../entities/volume-zscore-60d.md) | standard deviations | 0[^volume-zscore-60d-ce10f581504fc905] |

## Interpretation

- Despite its name, the numerator is a local IDR traded-value proxy. Do not treat it as USD volume or apply currency conversion from the name.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]
- Distinguish volume levels relative to history, volume changes, and return/volume relationships. Elevated activity alone does not specify price direction.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]
- This is a product, not a difference. A positive value can result from two positive or two negative inputs; inspect the components before describing the relationship.[^price-volume-divergence-20d-479884a35beae7b4]
- Positive and negative values describe the sign of the historical association; zero describes no linear association in that window. Correlation does not establish causation or forecast direction.[^return-volume-correlation-20d-8d61638a384656e3]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^dollar-volume-ratio-20d-7d0cc0bf704800f4]: [Dollar Volume Ratio 20D — source card](../sources/dollar-volume-ratio-20d-7d0cc0bf704800f4.md)
[^price-volume-divergence-20d-479884a35beae7b4]: [Price Volume Divergence 20D — source card](../sources/price-volume-divergence-20d-479884a35beae7b4.md)
[^return-volume-correlation-20d-8d61638a384656e3]: [Return Volume Correlation 20D — source card](../sources/return-volume-correlation-20d-8d61638a384656e3.md)
[^return-volume-correlation-60d-901b1cfd2fd2789b]: [Return Volume Correlation 60D — source card](../sources/return-volume-correlation-60d-901b1cfd2fd2789b.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
[^up-volume-share-20d-fc89bd6456b20391]: [Up Volume Share 20D — source card](../sources/up-volume-share-20d-fc89bd6456b20391.md)
[^volume-change-1d-698355a5148f6480]: [Volume Change 1D — source card](../sources/volume-change-1d-698355a5148f6480.md)
[^volume-change-5d-3bff3ce5f26118c6]: [Volume Change 5D — source card](../sources/volume-change-5d-3bff3ce5f26118c6.md)
[^volume-ratio-20d-942e0d7ead3779d9]: [Volume Ratio 20D — source card](../sources/volume-ratio-20d-942e0d7ead3779d9.md)
[^volume-zscore-20d-e673609330670838]: [Volume ZScore 20D — source card](../sources/volume-zscore-20d-e673609330670838.md)
[^volume-zscore-60d-ce10f581504fc905]: [Volume ZScore 60D — source card](../sources/volume-zscore-60d-ce10f581504fc905.md)
<!-- END GENERATED -->

## Human notes

