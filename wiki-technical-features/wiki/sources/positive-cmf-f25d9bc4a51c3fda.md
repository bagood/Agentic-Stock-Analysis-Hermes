---
type: source
title: Positive CMF — source card
description: 'Reference card for Positive CMF: definition, scale, history, availability, and interpretation.'
source_id: positive-cmf-f25d9bc4a51c3fda
corpus: technical-features
original_path: features/positive-cmf.md
raw_file: raw/positive-cmf-f25d9bc4a51c3fda/features/positive-cmf.md
content_sha256: d2d45b86ccf95895d6260bf38fb96a72aaa8fca5948e0e893d0c9bb38b3b99cd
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
- entities/positive-cmf.md
concepts:
- concepts/chaikin-money-flow.md
sources:
- id: positive-cmf-f25d9bc4a51c3fda
  resource: ../../raw/positive-cmf-f25d9bc4a51c3fda/features/positive-cmf.md
  title: features/positive-cmf.md
---

# Positive CMF — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Positive CMF**, in the **Chaikin Money Flow** navigation family, as: 1 when CMF > 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^positive-cmf-f25d9bc4a51c3fda]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^positive-cmf-f25d9bc4a51c3fda] |
| Historical observations / parameters | 20; crossover adds previous observation[^positive-cmf-f25d9bc4a51c3fda] |
| Publication lag (sessions) | 0[^positive-cmf-f25d9bc4a51c3fda] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^positive-cmf-f25d9bc4a51c3fda]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^positive-cmf-f25d9bc4a51c3fda]
- Distinguish CMF level, change, threshold flags, and zero-touch/crossover events. A crossover event alone does not specify its direction.[^positive-cmf-f25d9bc4a51c3fda]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^positive-cmf-f25d9bc4a51c3fda]

## Connections

- [Positive CMF](../entities/positive-cmf.md) — canonical feature documentation.
- [Chaikin Money Flow](../concepts/chaikin-money-flow.md) — family interpretation and related measurements.
- [CMF Value](cmf-value-f4507f69b72ac157.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^positive-cmf-f25d9bc4a51c3fda]
- [Strong Positive CMF](strong-positive-cmf-527cb72a2f6a1a31.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^positive-cmf-f25d9bc4a51c3fda]
- [Strong Negative CMF](strong-negative-cmf-820ea1ac31098c90.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^positive-cmf-f25d9bc4a51c3fda]
- [CMF Change 5D](cmf-change-5d-2131fc05097f425b.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^positive-cmf-f25d9bc4a51c3fda]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^positive-cmf-f25d9bc4a51c3fda]

[^positive-cmf-f25d9bc4a51c3fda]: [Original features/positive-cmf.md](../../raw/positive-cmf-f25d9bc4a51c3fda/features/positive-cmf.md)
<!-- END GENERATED -->

## Human notes

