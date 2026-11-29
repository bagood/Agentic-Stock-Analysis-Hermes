---
type: source
title: Crossover CMF — source card
description: 'Reference card for Crossover CMF: definition, scale, history, availability, and interpretation.'
source_id: crossover-cmf-69b98fb86d48d1d1
corpus: technical-features
original_path: features/crossover-cmf.md
raw_file: raw/crossover-cmf-69b98fb86d48d1d1/features/crossover-cmf.md
content_sha256: 1a9f24830ca1efb962503d976560868f7ad721eb787c57f43eb3dc9293046ebb
created: '2026-11-14T01:54:34Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T01:59:03Z'
coverage:
  complete: true
  total_lines: 36
  ranges:
  - - 1
    - 36
limitations:
- The card contains interpretation context, not observed market-data values or a complete backend implementation.
entities:
- entities/crossover-cmf.md
concepts:
- concepts/chaikin-money-flow.md
sources:
- id: crossover-cmf-69b98fb86d48d1d1
  resource: ../../raw/crossover-cmf-69b98fb86d48d1d1/features/crossover-cmf.md
  title: features/crossover-cmf.md
---

# Crossover CMF — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Crossover CMF**, in the **Chaikin Money Flow** navigation family, as: 1 when CMF(t-1)*CMF(t) <= 0 (includes touching zero); 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^crossover-cmf-69b98fb86d48d1d1]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^crossover-cmf-69b98fb86d48d1d1] |
| Historical observations / parameters | 20; crossover adds previous observation[^crossover-cmf-69b98fb86d48d1d1] |
| Publication lag (sessions) | 0[^crossover-cmf-69b98fb86d48d1d1] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^crossover-cmf-69b98fb86d48d1d1]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^crossover-cmf-69b98fb86d48d1d1]
- The comparison includes touching zero. Do not describe every active value as a strict sign crossing.[^crossover-cmf-69b98fb86d48d1d1]
- Distinguish CMF level, change, threshold flags, and zero-touch/crossover events. A crossover event alone does not specify its direction.[^crossover-cmf-69b98fb86d48d1d1]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^crossover-cmf-69b98fb86d48d1d1]

## Connections

- [Crossover CMF](../entities/crossover-cmf.md) — canonical feature documentation.
- [Chaikin Money Flow](../concepts/chaikin-money-flow.md) — family interpretation and related measurements.
- [CMF Value](cmf-value-f4507f69b72ac157.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^crossover-cmf-69b98fb86d48d1d1]
- [CMF Change 5D](cmf-change-5d-2131fc05097f425b.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^crossover-cmf-69b98fb86d48d1d1]
- [Strong Negative CMF](strong-negative-cmf-820ea1ac31098c90.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^crossover-cmf-69b98fb86d48d1d1]
- [Strong Positive CMF](strong-positive-cmf-527cb72a2f6a1a31.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^crossover-cmf-69b98fb86d48d1d1]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^crossover-cmf-69b98fb86d48d1d1]

[^crossover-cmf-69b98fb86d48d1d1]: [Original features/crossover-cmf.md](../../raw/crossover-cmf-69b98fb86d48d1d1/features/crossover-cmf.md)
<!-- END GENERATED -->

## Human notes

