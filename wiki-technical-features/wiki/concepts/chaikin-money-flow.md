---
type: concept
title: Chaikin Money Flow
description: Feature family with 7 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 8
sources:
- id: cmf-change-5d-2131fc05097f425b
  resource: ../sources/cmf-change-5d-2131fc05097f425b.md
  title: CMF Change 5D — source card
- id: cmf-value-f4507f69b72ac157
  resource: ../sources/cmf-value-f4507f69b72ac157.md
  title: CMF Value — source card
- id: crossover-cmf-69b98fb86d48d1d1
  resource: ../sources/crossover-cmf-69b98fb86d48d1d1.md
  title: Crossover CMF — source card
- id: negative-cmf-ae994bd036056b8b
  resource: ../sources/negative-cmf-ae994bd036056b8b.md
  title: Negative CMF — source card
- id: positive-cmf-f25d9bc4a51c3fda
  resource: ../sources/positive-cmf-f25d9bc4a51c3fda.md
  title: Positive CMF — source card
- id: strong-negative-cmf-820ea1ac31098c90
  resource: ../sources/strong-negative-cmf-820ea1ac31098c90.md
  title: Strong Negative CMF — source card
- id: strong-positive-cmf-527cb72a2f6a1a31
  resource: ../sources/strong-positive-cmf-527cb72a2f6a1a31.md
  title: Strong Positive CMF — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# Chaikin Money Flow

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Chaikin Money Flow** navigation family used by its explanatory cards.[^cmf-change-5d-2131fc05097f425b] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [CMF Change 5D](../entities/cmf-change-5d.md) | ratio difference | 0[^cmf-change-5d-2131fc05097f425b] |
| [CMF Value](../entities/cmf-value.md) | dimensionless ratio | 0[^cmf-value-f4507f69b72ac157] |
| [Crossover CMF](../entities/crossover-cmf.md) | binary 0/1 | 0[^crossover-cmf-69b98fb86d48d1d1] |
| [Negative CMF](../entities/negative-cmf.md) | binary 0/1 | 0[^negative-cmf-ae994bd036056b8b] |
| [Positive CMF](../entities/positive-cmf.md) | binary 0/1 | 0[^positive-cmf-f25d9bc4a51c3fda] |
| [Strong Negative CMF](../entities/strong-negative-cmf.md) | binary 0/1 | 0[^strong-negative-cmf-820ea1ac31098c90] |
| [Strong Positive CMF](../entities/strong-positive-cmf.md) | binary 0/1 | 0[^strong-positive-cmf-527cb72a2f6a1a31] |

## Interpretation

- Distinguish CMF level, change, threshold flags, and zero-touch/crossover events. A crossover event alone does not specify its direction.[^cmf-change-5d-2131fc05097f425b]
- The comparison includes touching zero. Do not describe every active value as a strict sign crossing.[^crossover-cmf-69b98fb86d48d1d1]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^cmf-change-5d-2131fc05097f425b]: [CMF Change 5D — source card](../sources/cmf-change-5d-2131fc05097f425b.md)
[^cmf-value-f4507f69b72ac157]: [CMF Value — source card](../sources/cmf-value-f4507f69b72ac157.md)
[^crossover-cmf-69b98fb86d48d1d1]: [Crossover CMF — source card](../sources/crossover-cmf-69b98fb86d48d1d1.md)
[^negative-cmf-ae994bd036056b8b]: [Negative CMF — source card](../sources/negative-cmf-ae994bd036056b8b.md)
[^positive-cmf-f25d9bc4a51c3fda]: [Positive CMF — source card](../sources/positive-cmf-f25d9bc4a51c3fda.md)
[^strong-negative-cmf-820ea1ac31098c90]: [Strong Negative CMF — source card](../sources/strong-negative-cmf-820ea1ac31098c90.md)
[^strong-positive-cmf-527cb72a2f6a1a31]: [Strong Positive CMF — source card](../sources/strong-positive-cmf-527cb72a2f6a1a31.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

