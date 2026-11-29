---
type: source
title: Strong Negative CMF — source card
description: 'Reference card for Strong Negative CMF: definition, scale, history, availability, and interpretation.'
source_id: strong-negative-cmf-820ea1ac31098c90
corpus: technical-features
original_path: features/strong-negative-cmf.md
raw_file: raw/strong-negative-cmf-820ea1ac31098c90/features/strong-negative-cmf.md
content_sha256: ee24fd3dc487e0cd02ef834c0728bc0d9700c19cc56a0392c4ade4a172df34ae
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
- entities/strong-negative-cmf.md
concepts:
- concepts/chaikin-money-flow.md
sources:
- id: strong-negative-cmf-820ea1ac31098c90
  resource: ../../raw/strong-negative-cmf-820ea1ac31098c90/features/strong-negative-cmf.md
  title: features/strong-negative-cmf.md
---

# Strong Negative CMF — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Strong Negative CMF**, in the **Chaikin Money Flow** navigation family, as: 1 when CMF <= -0.25; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^strong-negative-cmf-820ea1ac31098c90]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^strong-negative-cmf-820ea1ac31098c90] |
| Historical observations / parameters | 20; crossover adds previous observation[^strong-negative-cmf-820ea1ac31098c90] |
| Publication lag (sessions) | 0[^strong-negative-cmf-820ea1ac31098c90] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^strong-negative-cmf-820ea1ac31098c90]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^strong-negative-cmf-820ea1ac31098c90]
- Distinguish CMF level, change, threshold flags, and zero-touch/crossover events. A crossover event alone does not specify its direction.[^strong-negative-cmf-820ea1ac31098c90]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^strong-negative-cmf-820ea1ac31098c90]

## Connections

- [Strong Negative CMF](../entities/strong-negative-cmf.md) — canonical feature documentation.
- [Chaikin Money Flow](../concepts/chaikin-money-flow.md) — family interpretation and related measurements.
- [CMF Value](cmf-value-f4507f69b72ac157.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^strong-negative-cmf-820ea1ac31098c90]
- [Negative CMF](negative-cmf-ae994bd036056b8b.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^strong-negative-cmf-820ea1ac31098c90]
- [Strong Positive CMF](strong-positive-cmf-527cb72a2f6a1a31.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^strong-negative-cmf-820ea1ac31098c90]
- [CMF Change 5D](cmf-change-5d-2131fc05097f425b.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^strong-negative-cmf-820ea1ac31098c90]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^strong-negative-cmf-820ea1ac31098c90]

[^strong-negative-cmf-820ea1ac31098c90]: [Original features/strong-negative-cmf.md](../../raw/strong-negative-cmf-820ea1ac31098c90/features/strong-negative-cmf.md)
<!-- END GENERATED -->

## Human notes

