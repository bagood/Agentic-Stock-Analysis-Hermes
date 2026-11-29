---
type: concept
title: Moving-average distance and spread
description: Feature family with 6 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 7
sources:
- id: close-to-ema-10d-32dcecef82584d38
  resource: ../sources/close-to-ema-10d-32dcecef82584d38.md
  title: Close to EMA 10D — source card
- id: close-to-ema-20d-c227fc99ecbb2b6f
  resource: ../sources/close-to-ema-20d-c227fc99ecbb2b6f.md
  title: Close to EMA 20D — source card
- id: close-to-ema-50d-22ac2d3cd6ab2883
  resource: ../sources/close-to-ema-50d-22ac2d3cd6ab2883.md
  title: Close to EMA 50D — source card
- id: close-to-ema-5d-5bfad2385d76e1e3
  resource: ../sources/close-to-ema-5d-5bfad2385d76e1e3.md
  title: Close to EMA 5D — source card
- id: ema-10d-to-50d-spread-b9ee6c1e45699dfe
  resource: ../sources/ema-10d-to-50d-spread-b9ee6c1e45699dfe.md
  title: EMA 10D to 50D Spread — source card
- id: ema-5d-to-20d-spread-664f6a248deb93e8
  resource: ../sources/ema-5d-to-20d-spread-664f6a248deb93e8.md
  title: EMA 5D to 20D Spread — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# Moving-average distance and spread

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Moving-average distance and spread** navigation family used by its explanatory cards.[^close-to-ema-10d-32dcecef82584d38] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [Close to EMA 10D](../entities/close-to-ema-10d.md) | decimal ratio | 0[^close-to-ema-10d-32dcecef82584d38] |
| [Close to EMA 20D](../entities/close-to-ema-20d.md) | decimal ratio | 0[^close-to-ema-20d-c227fc99ecbb2b6f] |
| [Close to EMA 50D](../entities/close-to-ema-50d.md) | decimal ratio | 0[^close-to-ema-50d-22ac2d3cd6ab2883] |
| [Close to EMA 5D](../entities/close-to-ema-5d.md) | decimal ratio | 0[^close-to-ema-5d-5bfad2385d76e1e3] |
| [EMA 10D to 50D Spread](../entities/ema-10d-to-50d-spread.md) | decimal ratio | 0[^ema-10d-to-50d-spread-b9ee6c1e45699dfe] |
| [EMA 5D to 20D Spread](../entities/ema-5d-to-20d-spread.md) | decimal ratio | 0[^ema-5d-to-20d-spread-664f6a248deb93e8] |

## Interpretation

- Use the stated EMA and denominator. Close-to-EMA distance and fast-to-slow EMA spread measure different comparisons.[^close-to-ema-10d-32dcecef82584d38]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^close-to-ema-10d-32dcecef82584d38]: [Close to EMA 10D — source card](../sources/close-to-ema-10d-32dcecef82584d38.md)
[^close-to-ema-20d-c227fc99ecbb2b6f]: [Close to EMA 20D — source card](../sources/close-to-ema-20d-c227fc99ecbb2b6f.md)
[^close-to-ema-50d-22ac2d3cd6ab2883]: [Close to EMA 50D — source card](../sources/close-to-ema-50d-22ac2d3cd6ab2883.md)
[^close-to-ema-5d-5bfad2385d76e1e3]: [Close to EMA 5D — source card](../sources/close-to-ema-5d-5bfad2385d76e1e3.md)
[^ema-10d-to-50d-spread-b9ee6c1e45699dfe]: [EMA 10D to 50D Spread — source card](../sources/ema-10d-to-50d-spread-b9ee6c1e45699dfe.md)
[^ema-5d-to-20d-spread-664f6a248deb93e8]: [EMA 5D to 20D Spread — source card](../sources/ema-5d-to-20d-spread-664f6a248deb93e8.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

