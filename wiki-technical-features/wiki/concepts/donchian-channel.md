---
type: concept
title: Donchian channel
description: Feature family with 6 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 7
sources:
- id: donchian-overbought-c911c485f9d48106
  resource: ../sources/donchian-overbought-c911c485f9d48106.md
  title: Donchian Overbought — source card
- id: donchian-oversold-8ef99972024a5eb1
  resource: ../sources/donchian-oversold-8ef99972024a5eb1.md
  title: Donchian Oversold — source card
- id: donchian-percent-b-da7c7e6cf4371517
  resource: ../sources/donchian-percent-b-da7c7e6cf4371517.md
  title: Donchian Percent B — source card
- id: donchian-width-36acbe5cb5eb4dbf
  resource: ../sources/donchian-width-36acbe5cb5eb4dbf.md
  title: Donchian Width — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
- id: width-donchian-decreasing-24bca532102dbe21
  resource: ../sources/width-donchian-decreasing-24bca532102dbe21.md
  title: Width Donchian Decreasing — source card
- id: width-donchian-increasing-73b58236af259c34
  resource: ../sources/width-donchian-increasing-73b58236af259c34.md
  title: Width Donchian Increasing — source card
---

# Donchian channel

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Donchian channel** navigation family used by its explanatory cards.[^donchian-overbought-c911c485f9d48106] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [Donchian Overbought](../entities/donchian-overbought.md) | binary 0/1 | 0[^donchian-overbought-c911c485f9d48106] |
| [Donchian Oversold](../entities/donchian-oversold.md) | binary 0/1 | 0[^donchian-oversold-8ef99972024a5eb1] |
| [Donchian Percent B](../entities/donchian-percent-b.md) | dimensionless ratio; may be outside 0..1 | 0[^donchian-percent-b-da7c7e6cf4371517] |
| [Donchian Width](../entities/donchian-width.md) | decimal ratio | 0[^donchian-width-36acbe5cb5eb4dbf] |
| [Width Donchian Decreasing](../entities/width-donchian-decreasing.md) | binary 0/1 | 0[^width-donchian-decreasing-24bca532102dbe21] |
| [Width Donchian Increasing](../entities/width-donchian-increasing.md) | binary 0/1 | 0[^width-donchian-increasing-73b58236af259c34] |

## Interpretation

- The label records the stated threshold or band condition. It does not guarantee a reversal or supply a trade instruction.[^donchian-overbought-c911c485f9d48106]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^donchian-overbought-c911c485f9d48106]
- 0 means Close is at the lower band; 1 means it is at the upper band. Values below 0 or above 1 are allowed; do not clamp them or confuse this scale with oscillator points.[^donchian-percent-b-da7c7e6cf4371517]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^donchian-overbought-c911c485f9d48106]: [Donchian Overbought — source card](../sources/donchian-overbought-c911c485f9d48106.md)
[^donchian-oversold-8ef99972024a5eb1]: [Donchian Oversold — source card](../sources/donchian-oversold-8ef99972024a5eb1.md)
[^donchian-percent-b-da7c7e6cf4371517]: [Donchian Percent B — source card](../sources/donchian-percent-b-da7c7e6cf4371517.md)
[^donchian-width-36acbe5cb5eb4dbf]: [Donchian Width — source card](../sources/donchian-width-36acbe5cb5eb4dbf.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
[^width-donchian-decreasing-24bca532102dbe21]: [Width Donchian Decreasing — source card](../sources/width-donchian-decreasing-24bca532102dbe21.md)
[^width-donchian-increasing-73b58236af259c34]: [Width Donchian Increasing — source card](../sources/width-donchian-increasing-73b58236af259c34.md)
<!-- END GENERATED -->

## Human notes

