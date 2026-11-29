---
type: concept
title: Vortex
description: Feature family with 4 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 5
sources:
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
- id: vortex-negative-4ef3c1aeddbd5a85
  resource: ../sources/vortex-negative-4ef3c1aeddbd5a85.md
  title: Vortex Negative — source card
- id: vortex-positive-01bfca5c30b71844
  resource: ../sources/vortex-positive-01bfca5c30b71844.md
  title: Vortex Positive — source card
- id: vortex-positive-direction-60da1c252352935d
  resource: ../sources/vortex-positive-direction-60da1c252352935d.md
  title: Vortex Positive Direction — source card
- id: vortex-spread-72574ea13902d126
  resource: ../sources/vortex-spread-72574ea13902d126.md
  title: Vortex Spread — source card
---

# Vortex

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Vortex** navigation family used by its explanatory cards.[^vortex-negative-4ef3c1aeddbd5a85] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [Vortex Negative](../entities/vortex-negative.md) | dimensionless ratio | 0[^vortex-negative-4ef3c1aeddbd5a85] |
| [Vortex Positive Direction](../entities/vortex-positive-direction.md) | binary 0/1 | 0[^vortex-positive-direction-60da1c252352935d] |
| [Vortex Positive](../entities/vortex-positive.md) | dimensionless ratio | 0[^vortex-positive-01bfca5c30b71844] |
| [Vortex Spread](../entities/vortex-spread.md) | ratio difference | 0[^vortex-spread-72574ea13902d126] |

## Interpretation

- Use Positive and Negative together; the spread states their difference. A direction flag gives the comparison result without its magnitude.[^vortex-negative-4ef3c1aeddbd5a85]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
[^vortex-negative-4ef3c1aeddbd5a85]: [Vortex Negative — source card](../sources/vortex-negative-4ef3c1aeddbd5a85.md)
[^vortex-positive-01bfca5c30b71844]: [Vortex Positive — source card](../sources/vortex-positive-01bfca5c30b71844.md)
[^vortex-positive-direction-60da1c252352935d]: [Vortex Positive Direction — source card](../sources/vortex-positive-direction-60da1c252352935d.md)
[^vortex-spread-72574ea13902d126]: [Vortex Spread — source card](../sources/vortex-spread-72574ea13902d126.md)
<!-- END GENERATED -->

## Human notes

