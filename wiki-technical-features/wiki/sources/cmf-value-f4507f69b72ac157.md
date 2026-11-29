---
type: source
title: CMF Value — source card
description: 'Reference card for CMF Value: definition, scale, history, availability, and interpretation.'
source_id: cmf-value-f4507f69b72ac157
corpus: technical-features
original_path: features/cmf-value.md
raw_file: raw/cmf-value-f4507f69b72ac157/features/cmf-value.md
content_sha256: 1b3368d5b91e1f7bc1afae6f644936edf3ccdcac991f3990544c7a2c04fb9b5c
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
- entities/cmf-value.md
concepts:
- concepts/chaikin-money-flow.md
sources:
- id: cmf-value-f4507f69b72ac157
  resource: ../../raw/cmf-value-f4507f69b72ac157/features/cmf-value.md
  title: features/cmf-value.md
---

# CMF Value — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **CMF Value**, in the **Chaikin Money Flow** navigation family, as: Sum(money-flow multiplier * Volume,20) / sum(Volume,20)[^cmf-value-f4507f69b72ac157]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | dimensionless ratio[^cmf-value-f4507f69b72ac157] |
| Historical observations / parameters | 20 trading observation(s)[^cmf-value-f4507f69b72ac157] |
| Publication lag (sessions) | 0[^cmf-value-f4507f69b72ac157] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^cmf-value-f4507f69b72ac157]

## Interpretation notes

- Interpret the ratio using its stated numerator and denominator. A value of 1 is equality of those quantities, not automatically a neutral market signal.[^cmf-value-f4507f69b72ac157]
- Distinguish CMF level, change, threshold flags, and zero-touch/crossover events. A crossover event alone does not specify its direction.[^cmf-value-f4507f69b72ac157]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^cmf-value-f4507f69b72ac157]

## Connections

- [CMF Value](../entities/cmf-value.md) — canonical feature documentation.
- [Chaikin Money Flow](../concepts/chaikin-money-flow.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^cmf-value-f4507f69b72ac157]
- [Strong Negative CMF](strong-negative-cmf-820ea1ac31098c90.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^cmf-value-f4507f69b72ac157]
- [Strong Positive CMF](strong-positive-cmf-527cb72a2f6a1a31.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^cmf-value-f4507f69b72ac157]
- [CMF Change 5D](cmf-change-5d-2131fc05097f425b.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^cmf-value-f4507f69b72ac157]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^cmf-value-f4507f69b72ac157]

[^cmf-value-f4507f69b72ac157]: [Original features/cmf-value.md](../../raw/cmf-value-f4507f69b72ac157/features/cmf-value.md)
<!-- END GENERATED -->

## Human notes

