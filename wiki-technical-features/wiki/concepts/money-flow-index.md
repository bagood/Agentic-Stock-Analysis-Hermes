---
type: concept
title: Money Flow Index
description: Feature family with 5 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 6
sources:
- id: mfi-decreasing-1f7e6381508de511
  resource: ../sources/mfi-decreasing-1f7e6381508de511.md
  title: MFI Decreasing — source card
- id: mfi-increasing-181ca7133ba4a94c
  resource: ../sources/mfi-increasing-181ca7133ba4a94c.md
  title: MFI Increasing — source card
- id: mfi-overbought-8bac9302a7853946
  resource: ../sources/mfi-overbought-8bac9302a7853946.md
  title: MFI Overbought — source card
- id: mfi-oversold-f09196647b054737
  resource: ../sources/mfi-oversold-f09196647b054737.md
  title: MFI Oversold — source card
- id: mfi-value-94604e5c071d7d82
  resource: ../sources/mfi-value-94604e5c071d7d82.md
  title: MFI Value — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# Money Flow Index

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Money Flow Index** navigation family used by its explanatory cards.[^mfi-decreasing-1f7e6381508de511] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [MFI Decreasing](../entities/mfi-decreasing.md) | binary 0/1 | 0[^mfi-decreasing-1f7e6381508de511] |
| [MFI Increasing](../entities/mfi-increasing.md) | binary 0/1 | 0[^mfi-increasing-181ca7133ba4a94c] |
| [MFI Overbought](../entities/mfi-overbought.md) | binary 0/1 | 0[^mfi-overbought-8bac9302a7853946] |
| [MFI Oversold](../entities/mfi-oversold.md) | binary 0/1 | 0[^mfi-oversold-f09196647b054737] |
| [MFI Value](../entities/mfi-value.md) | points 0..100 | 0[^mfi-value-94604e5c071d7d82] |

## Interpretation

- Distinguish MFI level, threshold flags, and slopes of prior observations. A threshold flag alone does not establish a subsequent reversal.[^mfi-decreasing-1f7e6381508de511]
- The label records the stated threshold or band condition. It does not guarantee a reversal or supply a trade instruction.[^mfi-overbought-8bac9302a7853946]
- typical_price = (High + Low + Close) / 3. Preserve that price basis where it appears in the definition.[^mfi-value-94604e5c071d7d82]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^mfi-decreasing-1f7e6381508de511]: [MFI Decreasing — source card](../sources/mfi-decreasing-1f7e6381508de511.md)
[^mfi-increasing-181ca7133ba4a94c]: [MFI Increasing — source card](../sources/mfi-increasing-181ca7133ba4a94c.md)
[^mfi-overbought-8bac9302a7853946]: [MFI Overbought — source card](../sources/mfi-overbought-8bac9302a7853946.md)
[^mfi-oversold-f09196647b054737]: [MFI Oversold — source card](../sources/mfi-oversold-f09196647b054737.md)
[^mfi-value-94604e5c071d7d82]: [MFI Value — source card](../sources/mfi-value-94604e5c071d7d82.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

