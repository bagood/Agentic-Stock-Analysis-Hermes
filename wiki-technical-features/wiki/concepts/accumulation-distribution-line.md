---
type: concept
title: Accumulation Distribution Line
description: Feature family with 3 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 4
sources:
- id: accumulation-distribution-line-decreasin-5c5127744fbce53b
  resource: ../sources/accumulation-distribution-line-decreasin-5c5127744fbce53b.md
  title: Accumulation Distribution Line Decreasing — source card
- id: accumulation-distribution-line-increasin-2140706fd4e5a8de
  resource: ../sources/accumulation-distribution-line-increasin-2140706fd4e5a8de.md
  title: Accumulation Distribution Line Increasing — source card
- id: adl-change-5d-normalized-3e28b6989553083b
  resource: ../sources/adl-change-5d-normalized-3e28b6989553083b.md
  title: ADL Change 5D Normalized — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# Accumulation Distribution Line

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Accumulation Distribution Line** navigation family used by its explanatory cards.[^accumulation-distribution-line-decreasin-5c5127744fbce53b] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [Accumulation Distribution Line Decreasing](../entities/accumulation-distribution-line-decreasing.md) | binary 0/1 | 0[^accumulation-distribution-line-decreasin-5c5127744fbce53b] |
| [Accumulation Distribution Line Increasing](../entities/accumulation-distribution-line-increasing.md) | binary 0/1 | 0[^accumulation-distribution-line-increasin-2140706fd4e5a8de] |
| [ADL Change 5D Normalized](../entities/adl-change-5d-normalized.md) | dimensionless ratio | 0[^adl-change-5d-normalized-3e28b6989553083b] |

## Interpretation

- Distinguish cumulative ADL slope from its normalized change. These features depend on cumulative history and are not raw money-flow amounts.[^accumulation-distribution-line-decreasin-5c5127744fbce53b]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^accumulation-distribution-line-decreasin-5c5127744fbce53b]: [Accumulation Distribution Line Decreasing — source card](../sources/accumulation-distribution-line-decreasin-5c5127744fbce53b.md)
[^accumulation-distribution-line-increasin-2140706fd4e5a8de]: [Accumulation Distribution Line Increasing — source card](../sources/accumulation-distribution-line-increasin-2140706fd4e5a8de.md)
[^adl-change-5d-normalized-3e28b6989553083b]: [ADL Change 5D Normalized — source card](../sources/adl-change-5d-normalized-3e28b6989553083b.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

