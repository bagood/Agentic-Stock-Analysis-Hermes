---
type: source
title: MFI Overbought — source card
description: 'Reference card for MFI Overbought: definition, scale, history, availability, and interpretation.'
source_id: mfi-overbought-8bac9302a7853946
corpus: technical-features
original_path: features/mfi-overbought.md
raw_file: raw/mfi-overbought-8bac9302a7853946/features/mfi-overbought.md
content_sha256: ec74af82405764b9810a94f600b7270e39d7940dc4e64ba05cd3284f024c3ae3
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
- entities/mfi-overbought.md
concepts:
- concepts/money-flow-index.md
sources:
- id: mfi-overbought-8bac9302a7853946
  resource: ../../raw/mfi-overbought-8bac9302a7853946/features/mfi-overbought.md
  title: features/mfi-overbought.md
---

# MFI Overbought — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **MFI Overbought**, in the **Money Flow Index** navigation family, as: 1 when MFI >= 80; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^mfi-overbought-8bac9302a7853946]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^mfi-overbought-8bac9302a7853946] |
| Historical observations / parameters | 14 trading observation(s)[^mfi-overbought-8bac9302a7853946] |
| Publication lag (sessions) | 0[^mfi-overbought-8bac9302a7853946] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^mfi-overbought-8bac9302a7853946]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^mfi-overbought-8bac9302a7853946]
- The label records the stated threshold or band condition. It does not guarantee a reversal or supply a trade instruction.[^mfi-overbought-8bac9302a7853946]
- Distinguish MFI level, threshold flags, and slopes of prior observations. A threshold flag alone does not establish a subsequent reversal.[^mfi-overbought-8bac9302a7853946]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^mfi-overbought-8bac9302a7853946]

## Connections

- [MFI Overbought](../entities/mfi-overbought.md) — canonical feature documentation.
- [Money Flow Index](../concepts/money-flow-index.md) — family interpretation and related measurements.
- [MFI Decreasing](mfi-decreasing-1f7e6381508de511.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^mfi-overbought-8bac9302a7853946]
- [MFI Oversold](mfi-oversold-f09196647b054737.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^mfi-overbought-8bac9302a7853946]
- [MFI Increasing](mfi-increasing-181ca7133ba4a94c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^mfi-overbought-8bac9302a7853946]
- [MFI Value](mfi-value-94604e5c071d7d82.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^mfi-overbought-8bac9302a7853946]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^mfi-overbought-8bac9302a7853946]

[^mfi-overbought-8bac9302a7853946]: [Original features/mfi-overbought.md](../../raw/mfi-overbought-8bac9302a7853946/features/mfi-overbought.md)
<!-- END GENERATED -->

## Human notes

