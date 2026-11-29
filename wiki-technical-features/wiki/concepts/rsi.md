---
type: concept
title: RSI
description: Feature family with 8 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 9
sources:
- id: rsi-21-f6f96a800d686c10
  resource: ../sources/rsi-21-f6f96a800d686c10.md
  title: RSI 21 — source card
- id: rsi-7-dc7904ff6c6c8a86
  resource: ../sources/rsi-7-dc7904ff6c6c8a86.md
  title: RSI 7 — source card
- id: rsi-7-minus-21-363844a4f10d7903
  resource: ../sources/rsi-7-minus-21-363844a4f10d7903.md
  title: RSI 7 Minus 21 — source card
- id: rsi-down-trend-743eb4b75b660dfd
  resource: ../sources/rsi-down-trend-743eb4b75b660dfd.md
  title: RSI Down Trend — source card
- id: rsi-rate-of-change-10-144a726ca5c253d9
  resource: ../sources/rsi-rate-of-change-10-144a726ca5c253d9.md
  title: RSI Rate of Change 10 — source card
- id: rsi-rate-of-change-5-f3fdb873e1cd222f
  resource: ../sources/rsi-rate-of-change-5-f3fdb873e1cd222f.md
  title: RSI Rate of Change 5 — source card
- id: rsi-up-trend-a1c5a089b82836de
  resource: ../sources/rsi-up-trend-a1c5a089b82836de.md
  title: RSI Up Trend — source card
- id: rsi-value-2cdbd18637f678d7
  resource: ../sources/rsi-value-2cdbd18637f678d7.md
  title: RSI Value — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# RSI

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **RSI** navigation family used by its explanatory cards.[^rsi-21-f6f96a800d686c10] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [RSI 21](../entities/rsi-21.md) | points 0..100 | 0[^rsi-21-f6f96a800d686c10] |
| [RSI 7 Minus 21](../entities/rsi-7-minus-21.md) | RSI points | 0[^rsi-7-minus-21-363844a4f10d7903] |
| [RSI 7](../entities/rsi-7.md) | points 0..100 | 0[^rsi-7-dc7904ff6c6c8a86] |
| [RSI Down Trend](../entities/rsi-down-trend.md) | binary 0/1 | 0[^rsi-down-trend-743eb4b75b660dfd] |
| [RSI Rate of Change 10](../entities/rsi-rate-of-change-10.md) | RSI points | 0[^rsi-rate-of-change-10-144a726ca5c253d9] |
| [RSI Rate of Change 5](../entities/rsi-rate-of-change-5.md) | RSI points | 0[^rsi-rate-of-change-5-f3fdb873e1cd222f] |
| [RSI Up Trend](../entities/rsi-up-trend.md) | binary 0/1 | 0[^rsi-up-trend-a1c5a089b82836de] |
| [RSI Value](../entities/rsi-value.md) | points 0..100 | 0[^rsi-value-2cdbd18637f678d7] |

## Interpretation

- Keep RSI levels, point differences, and different lookbacks separate. Use the thresholds stated in each definition rather than substituting other RSI conventions.[^rsi-21-f6f96a800d686c10]
- Read 5 as a five-point RSI difference, not a 5% return or percentage change.[^rsi-7-minus-21-363844a4f10d7903]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^rsi-21-f6f96a800d686c10]: [RSI 21 — source card](../sources/rsi-21-f6f96a800d686c10.md)
[^rsi-7-dc7904ff6c6c8a86]: [RSI 7 — source card](../sources/rsi-7-dc7904ff6c6c8a86.md)
[^rsi-7-minus-21-363844a4f10d7903]: [RSI 7 Minus 21 — source card](../sources/rsi-7-minus-21-363844a4f10d7903.md)
[^rsi-down-trend-743eb4b75b660dfd]: [RSI Down Trend — source card](../sources/rsi-down-trend-743eb4b75b660dfd.md)
[^rsi-rate-of-change-10-144a726ca5c253d9]: [RSI Rate of Change 10 — source card](../sources/rsi-rate-of-change-10-144a726ca5c253d9.md)
[^rsi-rate-of-change-5-f3fdb873e1cd222f]: [RSI Rate of Change 5 — source card](../sources/rsi-rate-of-change-5-f3fdb873e1cd222f.md)
[^rsi-up-trend-a1c5a089b82836de]: [RSI Up Trend — source card](../sources/rsi-up-trend-a1c5a089b82836de.md)
[^rsi-value-2cdbd18637f678d7]: [RSI Value — source card](../sources/rsi-value-2cdbd18637f678d7.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

