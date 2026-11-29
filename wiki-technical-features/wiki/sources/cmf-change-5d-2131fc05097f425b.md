---
type: source
title: CMF Change 5D — source card
description: 'Reference card for CMF Change 5D: definition, scale, history, availability, and interpretation.'
source_id: cmf-change-5d-2131fc05097f425b
corpus: technical-features
original_path: features/cmf-change-5d.md
raw_file: raw/cmf-change-5d-2131fc05097f425b/features/cmf-change-5d.md
content_sha256: bd1da0d7ea477e7ae83e5b6152b66c09b9993c8e9a3964672136a60e4b4f8133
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
- entities/cmf-change-5d.md
concepts:
- concepts/chaikin-money-flow.md
sources:
- id: cmf-change-5d-2131fc05097f425b
  resource: ../../raw/cmf-change-5d-2131fc05097f425b/features/cmf-change-5d.md
  title: features/cmf-change-5d.md
---

# CMF Change 5D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **CMF Change 5D**, in the **Chaikin Money Flow** navigation family, as: CMF(t) - CMF(t-5)[^cmf-change-5d-2131fc05097f425b]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | ratio difference[^cmf-change-5d-2131fc05097f425b] |
| Historical observations / parameters | 20 plus 5-row difference[^cmf-change-5d-2131fc05097f425b] |
| Publication lag (sessions) | 0[^cmf-change-5d-2131fc05097f425b] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^cmf-change-5d-2131fc05097f425b]

## Interpretation notes

- This is a difference between ratio-valued quantities, not their percentage rate of change. Preserve the stated ordering of the subtraction.[^cmf-change-5d-2131fc05097f425b]
- Distinguish CMF level, change, threshold flags, and zero-touch/crossover events. A crossover event alone does not specify its direction.[^cmf-change-5d-2131fc05097f425b]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^cmf-change-5d-2131fc05097f425b]

## Connections

- [CMF Change 5D](../entities/cmf-change-5d.md) — canonical feature documentation.
- [Chaikin Money Flow](../concepts/chaikin-money-flow.md) — family interpretation and related measurements.
- [CMF Value](cmf-value-f4507f69b72ac157.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^cmf-change-5d-2131fc05097f425b]
- [Strong Negative CMF](strong-negative-cmf-820ea1ac31098c90.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^cmf-change-5d-2131fc05097f425b]
- [Strong Positive CMF](strong-positive-cmf-527cb72a2f6a1a31.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^cmf-change-5d-2131fc05097f425b]
- [Negative CMF](negative-cmf-ae994bd036056b8b.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^cmf-change-5d-2131fc05097f425b]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^cmf-change-5d-2131fc05097f425b]

[^cmf-change-5d-2131fc05097f425b]: [Original features/cmf-change-5d.md](../../raw/cmf-change-5d-2131fc05097f425b/features/cmf-change-5d.md)
<!-- END GENERATED -->

## Human notes

