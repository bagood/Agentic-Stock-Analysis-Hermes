---
type: concept
title: On Balance Volume
description: Feature family with 4 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 5
sources:
- id: obv-change-5d-normalized-346855859db0b4ed
  resource: ../sources/obv-change-5d-normalized-346855859db0b4ed.md
  title: OBV Change 5D Normalized — source card
- id: obv-to-ma20-ratio-c2d23566c19a630d
  resource: ../sources/obv-to-ma20-ratio-c2d23566c19a630d.md
  title: OBV to MA20 Ratio — source card
- id: on-balance-volume-decreasing-c4840f6fa222e994
  resource: ../sources/on-balance-volume-decreasing-c4840f6fa222e994.md
  title: On Balance Volume Decreasing — source card
- id: on-balance-volume-increasing-819bc7853f9f5b54
  resource: ../sources/on-balance-volume-increasing-819bc7853f9f5b54.md
  title: On Balance Volume Increasing — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# On Balance Volume

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **On Balance Volume** navigation family used by its explanatory cards.[^obv-change-5d-normalized-346855859db0b4ed] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [OBV Change 5D Normalized](../entities/obv-change-5d-normalized.md) | dimensionless ratio | 0[^obv-change-5d-normalized-346855859db0b4ed] |
| [OBV to MA20 Ratio](../entities/obv-to-ma20-ratio.md) | dimensionless ratio | 0[^obv-to-ma20-ratio-c2d23566c19a630d] |
| [On Balance Volume Decreasing](../entities/on-balance-volume-decreasing.md) | binary 0/1 | 0[^on-balance-volume-decreasing-c4840f6fa222e994] |
| [On Balance Volume Increasing](../entities/on-balance-volume-increasing.md) | binary 0/1 | 0[^on-balance-volume-increasing-819bc7853f9f5b54] |

## Interpretation

- Distinguish cumulative OBV slope, its ratio to a moving average, and normalized change. Cumulative history and denominator choice affect interpretation.[^obv-change-5d-normalized-346855859db0b4ed]
- The denominator is the mean of signed cumulative OBV, not its mean absolute value. A ratio above 1 alone does not establish positive OBV or accumulation.[^obv-to-ma20-ratio-c2d23566c19a630d]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^obv-change-5d-normalized-346855859db0b4ed]: [OBV Change 5D Normalized — source card](../sources/obv-change-5d-normalized-346855859db0b4ed.md)
[^obv-to-ma20-ratio-c2d23566c19a630d]: [OBV to MA20 Ratio — source card](../sources/obv-to-ma20-ratio-c2d23566c19a630d.md)
[^on-balance-volume-decreasing-c4840f6fa222e994]: [On Balance Volume Decreasing — source card](../sources/on-balance-volume-decreasing-c4840f6fa222e994.md)
[^on-balance-volume-increasing-819bc7853f9f5b54]: [On Balance Volume Increasing — source card](../sources/on-balance-volume-increasing-819bc7853f9f5b54.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

