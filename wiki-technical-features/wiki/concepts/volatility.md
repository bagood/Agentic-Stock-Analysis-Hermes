---
type: concept
title: Volatility
description: Feature family with 6 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 7
sources:
- id: atr-percent-14d-0da91ff67c410918
  resource: ../sources/atr-percent-14d-0da91ff67c410918.md
  title: ATR Percent 14D — source card
- id: realized-volatility-20d-303d7bd207d7f544
  resource: ../sources/realized-volatility-20d-303d7bd207d7f544.md
  title: Realized Volatility 20D — source card
- id: realized-volatility-5d-26fa6fb2eae45a35
  resource: ../sources/realized-volatility-5d-26fa6fb2eae45a35.md
  title: Realized Volatility 5D — source card
- id: realized-volatility-60d-a3a0424c807130a7
  resource: ../sources/realized-volatility-60d-a3a0424c807130a7.md
  title: Realized Volatility 60D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
- id: volatility-20d-to-60d-ratio-f3d971a087721d87
  resource: ../sources/volatility-20d-to-60d-ratio-f3d971a087721d87.md
  title: Volatility 20D to 60D Ratio — source card
- id: volatility-5d-to-20d-ratio-6a052590cd36c1f0
  resource: ../sources/volatility-5d-to-20d-ratio-6a052590cd36c1f0.md
  title: Volatility 5D to 20D Ratio — source card
---

# Volatility

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Volatility** navigation family used by its explanatory cards.[^atr-percent-14d-0da91ff67c410918] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [ATR Percent 14D](../entities/atr-percent-14d.md) | decimal ratio | 0[^atr-percent-14d-0da91ff67c410918] |
| [Realized Volatility 20D](../entities/realized-volatility-20d.md) | annualized decimal volatility | 0[^realized-volatility-20d-303d7bd207d7f544] |
| [Realized Volatility 5D](../entities/realized-volatility-5d.md) | annualized decimal volatility | 0[^realized-volatility-5d-26fa6fb2eae45a35] |
| [Realized Volatility 60D](../entities/realized-volatility-60d.md) | annualized decimal volatility | 0[^realized-volatility-60d-a3a0424c807130a7] |
| [Volatility 20D to 60D Ratio](../entities/volatility-20d-to-60d-ratio.md) | dimensionless ratio | 0[^volatility-20d-to-60d-ratio-f3d971a087721d87] |
| [Volatility 5D to 20D Ratio](../entities/volatility-5d-to-20d-ratio.md) | dimensionless ratio | 0[^volatility-5d-to-20d-ratio-6a052590cd36c1f0] |

## Interpretation

- Use these features for movement magnitude and comparisons across lookbacks. Volatility alone does not identify price direction.[^atr-percent-14d-0da91ff67c410918]
- Read 0.20 as 20% annualized volatility. The sqrt(252) factor annualizes the historical estimate; it is not a 5-, 10-, or 20-session expected return.[^realized-volatility-20d-303d7bd207d7f544]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^atr-percent-14d-0da91ff67c410918]: [ATR Percent 14D — source card](../sources/atr-percent-14d-0da91ff67c410918.md)
[^realized-volatility-20d-303d7bd207d7f544]: [Realized Volatility 20D — source card](../sources/realized-volatility-20d-303d7bd207d7f544.md)
[^realized-volatility-5d-26fa6fb2eae45a35]: [Realized Volatility 5D — source card](../sources/realized-volatility-5d-26fa6fb2eae45a35.md)
[^realized-volatility-60d-a3a0424c807130a7]: [Realized Volatility 60D — source card](../sources/realized-volatility-60d-a3a0424c807130a7.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
[^volatility-20d-to-60d-ratio-f3d971a087721d87]: [Volatility 20D to 60D Ratio — source card](../sources/volatility-20d-to-60d-ratio-f3d971a087721d87.md)
[^volatility-5d-to-20d-ratio-6a052590cd36c1f0]: [Volatility 5D to 20D Ratio — source card](../sources/volatility-5d-to-20d-ratio-6a052590cd36c1f0.md)
<!-- END GENERATED -->

## Human notes

