---
type: concept
title: Directional movement and ADX
description: Feature family with 8 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 9
sources:
- id: adx-change-5d-8db35eb6c69eb642
  resource: ../sources/adx-change-5d-8db35eb6c69eb642.md
  title: ADX Change 5D — source card
- id: adx-strong-trend-d8897d6d94da8f0c
  resource: ../sources/adx-strong-trend-d8897d6d94da8f0c.md
  title: ADX Strong Trend — source card
- id: adx-value-06f9a3057b3cc4cf
  resource: ../sources/adx-value-06f9a3057b3cc4cf.md
  title: ADX Value — source card
- id: adxr-value-7310afb71cf27aa1
  resource: ../sources/adxr-value-7310afb71cf27aa1.md
  title: ADXR Value — source card
- id: directional-index-spread-6620e26fa41d240d
  resource: ../sources/directional-index-spread-6620e26fa41d240d.md
  title: Directional Index Spread — source card
- id: minus-directional-index-82706556d4294784
  resource: ../sources/minus-directional-index-82706556d4294784.md
  title: Minus Directional Index — source card
- id: plus-directional-index-246752faebab2719
  resource: ../sources/plus-directional-index-246752faebab2719.md
  title: Plus Directional Index — source card
- id: positive-direction-0bcec9338ebe2ab8
  resource: ../sources/positive-direction-0bcec9338ebe2ab8.md
  title: Positive Direction — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# Directional movement and ADX

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Directional movement and ADX** navigation family used by its explanatory cards.[^adx-change-5d-8db35eb6c69eb642] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [ADX Change 5D](../entities/adx-change-5d.md) | points | 0[^adx-change-5d-8db35eb6c69eb642] |
| [ADX Strong Trend](../entities/adx-strong-trend.md) | binary 0/1 | 0[^adx-strong-trend-d8897d6d94da8f0c] |
| [ADX Value](../entities/adx-value.md) | index points | 0[^adx-value-06f9a3057b3cc4cf] |
| [ADXR Value](../entities/adxr-value.md) | index points | 0[^adxr-value-7310afb71cf27aa1] |
| [Directional Index Spread](../entities/directional-index-spread.md) | points | 0[^directional-index-spread-6620e26fa41d240d] |
| [Minus Directional Index](../entities/minus-directional-index.md) | index points | 0[^minus-directional-index-82706556d4294784] |
| [Plus Directional Index](../entities/plus-directional-index.md) | index points | 0[^plus-directional-index-246752faebab2719] |
| [Positive Direction](../entities/positive-direction.md) | binary 0/1 | 0[^positive-direction-0bcec9338ebe2ab8] |

## Interpretation

- Separate directional balance (Plus versus Minus Directional Index) from trend strength (ADX/ADXR). Strength alone does not specify a rising or falling price trend.[^adx-change-5d-8db35eb6c69eb642]
- A larger value describes stronger directional movement, not an inherently bullish direction.[^adx-value-06f9a3057b3cc4cf]
- Do not replace ADXR with ADX; they are separately supplied strength measures.[^adxr-value-7310afb71cf27aa1]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^adx-change-5d-8db35eb6c69eb642]: [ADX Change 5D — source card](../sources/adx-change-5d-8db35eb6c69eb642.md)
[^adx-strong-trend-d8897d6d94da8f0c]: [ADX Strong Trend — source card](../sources/adx-strong-trend-d8897d6d94da8f0c.md)
[^adx-value-06f9a3057b3cc4cf]: [ADX Value — source card](../sources/adx-value-06f9a3057b3cc4cf.md)
[^adxr-value-7310afb71cf27aa1]: [ADXR Value — source card](../sources/adxr-value-7310afb71cf27aa1.md)
[^directional-index-spread-6620e26fa41d240d]: [Directional Index Spread — source card](../sources/directional-index-spread-6620e26fa41d240d.md)
[^minus-directional-index-82706556d4294784]: [Minus Directional Index — source card](../sources/minus-directional-index-82706556d4294784.md)
[^plus-directional-index-246752faebab2719]: [Plus Directional Index — source card](../sources/plus-directional-index-246752faebab2719.md)
[^positive-direction-0bcec9338ebe2ab8]: [Positive Direction — source card](../sources/positive-direction-0bcec9338ebe2ab8.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

