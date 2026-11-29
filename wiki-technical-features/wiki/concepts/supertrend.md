---
type: concept
title: SuperTrend
description: Feature family with 3 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 4
sources:
- id: supertrend-bearish-baa1cce2ca460769
  resource: ../sources/supertrend-bearish-baa1cce2ca460769.md
  title: SuperTrend Bearish — source card
- id: supertrend-bullish-2ac1878bb5db2dfe
  resource: ../sources/supertrend-bullish-2ac1878bb5db2dfe.md
  title: SuperTrend Bullish — source card
- id: supertrend-change-65124dcb95db1c11
  resource: ../sources/supertrend-change-65124dcb95db1c11.md
  title: SuperTrend Change — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# SuperTrend

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **SuperTrend** navigation family used by its explanatory cards.[^supertrend-bearish-baa1cce2ca460769] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [SuperTrend Bearish](../entities/supertrend-bearish.md) | binary 0/1 | 0[^supertrend-bearish-baa1cce2ca460769] |
| [SuperTrend Bullish](../entities/supertrend-bullish.md) | binary 0/1 | 0[^supertrend-bullish-2ac1878bb5db2dfe] |
| [SuperTrend Change](../entities/supertrend-change.md) | binary 0/1 | 0[^supertrend-change-65124dcb95db1c11] |

## Interpretation

- Use the Bullish and Bearish flags to identify the reported band state. The Change flag records a state change without specifying its direction.[^supertrend-bearish-baa1cce2ca460769]
- Use the corresponding level or state features to identify the direction of the change.[^supertrend-change-65124dcb95db1c11]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^supertrend-bearish-baa1cce2ca460769]: [SuperTrend Bearish — source card](../sources/supertrend-bearish-baa1cce2ca460769.md)
[^supertrend-bullish-2ac1878bb5db2dfe]: [SuperTrend Bullish — source card](../sources/supertrend-bullish-2ac1878bb5db2dfe.md)
[^supertrend-change-65124dcb95db1c11]: [SuperTrend Change — source card](../sources/supertrend-change-65124dcb95db1c11.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

