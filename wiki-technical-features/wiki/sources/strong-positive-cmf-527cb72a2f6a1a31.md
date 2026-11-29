---
type: source
title: Strong Positive CMF — source card
description: 'Reference card for Strong Positive CMF: definition, scale, history, availability, and interpretation.'
source_id: strong-positive-cmf-527cb72a2f6a1a31
corpus: technical-features
original_path: features/strong-positive-cmf.md
raw_file: raw/strong-positive-cmf-527cb72a2f6a1a31/features/strong-positive-cmf.md
content_sha256: 435047f0f0d7231e02c34a48f5cd856508caf3bd0007992ffea1f6bfaca582eb
created: '2026-11-14T01:54:34Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T01:59:03Z'
coverage:
  complete: true
  total_lines: 35
  ranges:
  - - 1
    - 35
limitations:
- The card contains interpretation context, not observed market-data values or a complete backend implementation.
entities:
- entities/strong-positive-cmf.md
concepts:
- concepts/chaikin-money-flow.md
sources:
- id: strong-positive-cmf-527cb72a2f6a1a31
  resource: ../../raw/strong-positive-cmf-527cb72a2f6a1a31/features/strong-positive-cmf.md
  title: features/strong-positive-cmf.md
---

# Strong Positive CMF — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Strong Positive CMF**, in the **Chaikin Money Flow** navigation family, as: 1 when CMF >= 0.25; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^strong-positive-cmf-527cb72a2f6a1a31]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^strong-positive-cmf-527cb72a2f6a1a31] |
| Historical observations / parameters | 20; crossover adds previous observation[^strong-positive-cmf-527cb72a2f6a1a31] |
| Publication lag (sessions) | 0[^strong-positive-cmf-527cb72a2f6a1a31] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^strong-positive-cmf-527cb72a2f6a1a31]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^strong-positive-cmf-527cb72a2f6a1a31]
- Distinguish CMF level, change, threshold flags, and zero-touch/crossover events. A crossover event alone does not specify its direction.[^strong-positive-cmf-527cb72a2f6a1a31]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^strong-positive-cmf-527cb72a2f6a1a31]

## Connections

- [Strong Positive CMF](../entities/strong-positive-cmf.md) — canonical feature documentation.
- [Chaikin Money Flow](../concepts/chaikin-money-flow.md) — family interpretation and related measurements.
- [CMF Value](cmf-value-f4507f69b72ac157.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^strong-positive-cmf-527cb72a2f6a1a31]
- [Positive CMF](positive-cmf-f25d9bc4a51c3fda.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^strong-positive-cmf-527cb72a2f6a1a31]
- [Strong Negative CMF](strong-negative-cmf-820ea1ac31098c90.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^strong-positive-cmf-527cb72a2f6a1a31]
- [CMF Change 5D](cmf-change-5d-2131fc05097f425b.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^strong-positive-cmf-527cb72a2f6a1a31]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^strong-positive-cmf-527cb72a2f6a1a31]

[^strong-positive-cmf-527cb72a2f6a1a31]: [Original features/strong-positive-cmf.md](../../raw/strong-positive-cmf-527cb72a2f6a1a31/features/strong-positive-cmf.md)
<!-- END GENERATED -->

## Human notes

