---
type: concept
title: ATR trailing stop
description: Feature family with 3 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 4
sources:
- id: atr-bearish-c59c0d4562b580f3
  resource: ../sources/atr-bearish-c59c0d4562b580f3.md
  title: ATR Bearish — source card
- id: atr-bullish-54f1aae3daf6babe
  resource: ../sources/atr-bullish-54f1aae3daf6babe.md
  title: ATR Bullish — source card
- id: atr-stop-distance-percent-5e81f2a973ca9db1
  resource: ../sources/atr-stop-distance-percent-5e81f2a973ca9db1.md
  title: ATR Stop Distance Percent — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# ATR trailing stop

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **ATR trailing stop** navigation family used by its explanatory cards.[^atr-bearish-c59c0d4562b580f3] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [ATR Bearish](../entities/atr-bearish.md) | binary 0/1 | 0[^atr-bearish-c59c0d4562b580f3] |
| [ATR Bullish](../entities/atr-bullish.md) | binary 0/1 | 0[^atr-bullish-54f1aae3daf6babe] |
| [ATR Stop Distance Percent](../entities/atr-stop-distance-percent.md) | decimal ratio | 0[^atr-stop-distance-percent-5e81f2a973ca9db1] |

## Interpretation

- Read stop-presence flags together with stop distance. A presence flag does not provide the numeric stop price.[^atr-bearish-c59c0d4562b580f3]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^atr-bearish-c59c0d4562b580f3]: [ATR Bearish — source card](../sources/atr-bearish-c59c0d4562b580f3.md)
[^atr-bullish-54f1aae3daf6babe]: [ATR Bullish — source card](../sources/atr-bullish-54f1aae3daf6babe.md)
[^atr-stop-distance-percent-5e81f2a973ca9db1]: [ATR Stop Distance Percent — source card](../sources/atr-stop-distance-percent-5e81f2a973ca9db1.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

