---
type: source
title: Negative CMF — source card
description: 'Reference card for Negative CMF: definition, scale, history, availability, and interpretation.'
source_id: negative-cmf-ae994bd036056b8b
corpus: technical-features
original_path: features/negative-cmf.md
raw_file: raw/negative-cmf-ae994bd036056b8b/features/negative-cmf.md
content_sha256: 298168acafdf8166c4cab731f92f8d6d728087263e455e50f4aa06fa3da82fac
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
- entities/negative-cmf.md
concepts:
- concepts/chaikin-money-flow.md
sources:
- id: negative-cmf-ae994bd036056b8b
  resource: ../../raw/negative-cmf-ae994bd036056b8b/features/negative-cmf.md
  title: features/negative-cmf.md
---

# Negative CMF — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Negative CMF**, in the **Chaikin Money Flow** navigation family, as: 1 when CMF <= 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^negative-cmf-ae994bd036056b8b]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^negative-cmf-ae994bd036056b8b] |
| Historical observations / parameters | 20; crossover adds previous observation[^negative-cmf-ae994bd036056b8b] |
| Publication lag (sessions) | 0[^negative-cmf-ae994bd036056b8b] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^negative-cmf-ae994bd036056b8b]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^negative-cmf-ae994bd036056b8b]
- Distinguish CMF level, change, threshold flags, and zero-touch/crossover events. A crossover event alone does not specify its direction.[^negative-cmf-ae994bd036056b8b]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^negative-cmf-ae994bd036056b8b]

## Connections

- [Negative CMF](../entities/negative-cmf.md) — canonical feature documentation.
- [Chaikin Money Flow](../concepts/chaikin-money-flow.md) — family interpretation and related measurements.
- [CMF Value](cmf-value-f4507f69b72ac157.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^negative-cmf-ae994bd036056b8b]
- [Strong Negative CMF](strong-negative-cmf-820ea1ac31098c90.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^negative-cmf-ae994bd036056b8b]
- [Strong Positive CMF](strong-positive-cmf-527cb72a2f6a1a31.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^negative-cmf-ae994bd036056b8b]
- [CMF Change 5D](cmf-change-5d-2131fc05097f425b.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^negative-cmf-ae994bd036056b8b]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^negative-cmf-ae994bd036056b8b]

[^negative-cmf-ae994bd036056b8b]: [Original features/negative-cmf.md](../../raw/negative-cmf-ae994bd036056b8b/features/negative-cmf.md)
<!-- END GENERATED -->

## Human notes

