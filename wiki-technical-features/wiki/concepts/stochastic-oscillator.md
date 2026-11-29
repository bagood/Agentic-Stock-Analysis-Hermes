---
type: concept
title: Stochastic oscillator
description: Feature family with 6 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 7
sources:
- id: stochastic-d-value-080a661cb5c062ba
  resource: ../sources/stochastic-d-value-080a661cb5c062ba.md
  title: Stochastic D Value — source card
- id: stochastic-j-c99d993aadb77fc5
  resource: ../sources/stochastic-j-c99d993aadb77fc5.md
  title: Stochastic J — source card
- id: stochastic-k-minus-d-762eab66ba7774c3
  resource: ../sources/stochastic-k-minus-d-762eab66ba7774c3.md
  title: Stochastic K Minus D — source card
- id: stochastic-k-value-20500022c94f93e0
  resource: ../sources/stochastic-k-value-20500022c94f93e0.md
  title: Stochastic K Value — source card
- id: stochastic-oscillator-overbought-d0700d666a955c4a
  resource: ../sources/stochastic-oscillator-overbought-d0700d666a955c4a.md
  title: Stochastic Oscillator Overbought — source card
- id: stochastic-oscillator-oversold-9df7f8314c55b15d
  resource: ../sources/stochastic-oscillator-oversold-9df7f8314c55b15d.md
  title: Stochastic Oscillator Oversold — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# Stochastic oscillator

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Stochastic oscillator** navigation family used by its explanatory cards.[^stochastic-d-value-080a661cb5c062ba] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [Stochastic D Value](../entities/stochastic-d-value.md) | points; K/D 0..100; J and spread may exceed that range | 0[^stochastic-d-value-080a661cb5c062ba] |
| [Stochastic J](../entities/stochastic-j.md) | points; K/D 0..100; J and spread may exceed that range | 0[^stochastic-j-c99d993aadb77fc5] |
| [Stochastic K Minus D](../entities/stochastic-k-minus-d.md) | points; K/D 0..100; J and spread may exceed that range | 0[^stochastic-k-minus-d-762eab66ba7774c3] |
| [Stochastic K Value](../entities/stochastic-k-value.md) | points; K/D 0..100; J and spread may exceed that range | 0[^stochastic-k-value-20500022c94f93e0] |
| [Stochastic Oscillator Overbought](../entities/stochastic-oscillator-overbought.md) | binary 0/1 | 0[^stochastic-oscillator-overbought-d0700d666a955c4a] |
| [Stochastic Oscillator Oversold](../entities/stochastic-oscillator-oversold.md) | binary 0/1 | 0[^stochastic-oscillator-oversold-9df7f8314c55b15d] |

## Interpretation

- Distinguish K, D, J, and K-minus-D. The catalog range for K/D does not constrain J or their spread to 0..100.[^stochastic-d-value-080a661cb5c062ba]
- The label records the stated threshold or band condition. It does not guarantee a reversal or supply a trade instruction.[^stochastic-oscillator-overbought-d0700d666a955c4a]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^stochastic-d-value-080a661cb5c062ba]: [Stochastic D Value — source card](../sources/stochastic-d-value-080a661cb5c062ba.md)
[^stochastic-j-c99d993aadb77fc5]: [Stochastic J — source card](../sources/stochastic-j-c99d993aadb77fc5.md)
[^stochastic-k-minus-d-762eab66ba7774c3]: [Stochastic K Minus D — source card](../sources/stochastic-k-minus-d-762eab66ba7774c3.md)
[^stochastic-k-value-20500022c94f93e0]: [Stochastic K Value — source card](../sources/stochastic-k-value-20500022c94f93e0.md)
[^stochastic-oscillator-overbought-d0700d666a955c4a]: [Stochastic Oscillator Overbought — source card](../sources/stochastic-oscillator-overbought-d0700d666a955c4a.md)
[^stochastic-oscillator-oversold-9df7f8314c55b15d]: [Stochastic Oscillator Oversold — source card](../sources/stochastic-oscillator-oversold-9df7f8314c55b15d.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

