---
type: concept
title: Bollinger bands
description: Feature family with 6 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 7
sources:
- id: bollinger-overbought-8d21520564770d73
  resource: ../sources/bollinger-overbought-8d21520564770d73.md
  title: Bollinger Overbought — source card
- id: bollinger-oversold-82dc273cc79d9838
  resource: ../sources/bollinger-oversold-82dc273cc79d9838.md
  title: Bollinger Oversold — source card
- id: bollinger-percent-b-7d9db3ac7a663d4c
  resource: ../sources/bollinger-percent-b-7d9db3ac7a663d4c.md
  title: Bollinger Percent B — source card
- id: bollinger-width-f29a0668e0656bda
  resource: ../sources/bollinger-width-f29a0668e0656bda.md
  title: Bollinger Width — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
- id: width-bollinger-decreasing-8fc63c176c5d98f9
  resource: ../sources/width-bollinger-decreasing-8fc63c176c5d98f9.md
  title: Width Bollinger Decreasing — source card
- id: width-bollinger-increasing-ad18e7ade61314be
  resource: ../sources/width-bollinger-increasing-ad18e7ade61314be.md
  title: Width Bollinger Increasing — source card
---

# Bollinger bands

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Bollinger bands** navigation family used by its explanatory cards.[^bollinger-overbought-8d21520564770d73] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [Bollinger Overbought](../entities/bollinger-overbought.md) | binary 0/1 | 0[^bollinger-overbought-8d21520564770d73] |
| [Bollinger Oversold](../entities/bollinger-oversold.md) | binary 0/1 | 0[^bollinger-oversold-82dc273cc79d9838] |
| [Bollinger Percent B](../entities/bollinger-percent-b.md) | dimensionless ratio; may be outside 0..1 | 0[^bollinger-percent-b-7d9db3ac7a663d4c] |
| [Bollinger Width](../entities/bollinger-width.md) | decimal ratio | 0[^bollinger-width-f29a0668e0656bda] |
| [Width Bollinger Decreasing](../entities/width-bollinger-decreasing.md) | binary 0/1 | 0[^width-bollinger-decreasing-8fc63c176c5d98f9] |
| [Width Bollinger Increasing](../entities/width-bollinger-increasing.md) | binary 0/1 | 0[^width-bollinger-increasing-ad18e7ade61314be] |

## Interpretation

- The label records the stated threshold or band condition. It does not guarantee a reversal or supply a trade instruction.[^bollinger-overbought-8d21520564770d73]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^bollinger-overbought-8d21520564770d73]
- 0 means Close is at the lower band; 1 means it is at the upper band. Values below 0 or above 1 are allowed; do not clamp them or confuse this scale with oscillator points.[^bollinger-percent-b-7d9db3ac7a663d4c]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^bollinger-overbought-8d21520564770d73]: [Bollinger Overbought — source card](../sources/bollinger-overbought-8d21520564770d73.md)
[^bollinger-oversold-82dc273cc79d9838]: [Bollinger Oversold — source card](../sources/bollinger-oversold-82dc273cc79d9838.md)
[^bollinger-percent-b-7d9db3ac7a663d4c]: [Bollinger Percent B — source card](../sources/bollinger-percent-b-7d9db3ac7a663d4c.md)
[^bollinger-width-f29a0668e0656bda]: [Bollinger Width — source card](../sources/bollinger-width-f29a0668e0656bda.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
[^width-bollinger-decreasing-8fc63c176c5d98f9]: [Width Bollinger Decreasing — source card](../sources/width-bollinger-decreasing-8fc63c176c5d98f9.md)
[^width-bollinger-increasing-ad18e7ade61314be]: [Width Bollinger Increasing — source card](../sources/width-bollinger-increasing-ad18e7ade61314be.md)
<!-- END GENERATED -->

## Human notes

