---
type: source
title: MFI Increasing — source card
description: 'Reference card for MFI Increasing: definition, scale, history, availability, and interpretation.'
source_id: mfi-increasing-181ca7133ba4a94c
corpus: technical-features
original_path: features/mfi-increasing.md
raw_file: raw/mfi-increasing-181ca7133ba4a94c/features/mfi-increasing.md
content_sha256: fb54719bacd6afbd95c75cbe04115b5720764ee5be664b2172fab6684006a877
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
- entities/mfi-increasing.md
concepts:
- concepts/money-flow-index.md
sources:
- id: mfi-increasing-181ca7133ba4a94c
  resource: ../../raw/mfi-increasing-181ca7133ba4a94c/features/mfi-increasing.md
  title: features/mfi-increasing.md
---

# MFI Increasing — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **MFI Increasing**, in the **Money Flow Index** navigation family, as: 1 when normalized least-squares slope of previous 5 MFI observations > 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^mfi-increasing-181ca7133ba4a94c]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^mfi-increasing-181ca7133ba4a94c] |
| Historical observations / parameters | MFI(14) plus prior 5-row slope[^mfi-increasing-181ca7133ba4a94c] |
| Publication lag (sessions) | 0[^mfi-increasing-181ca7133ba4a94c] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^mfi-increasing-181ca7133ba4a94c]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^mfi-increasing-181ca7133ba4a94c]
- Distinguish MFI level, threshold flags, and slopes of prior observations. A threshold flag alone does not establish a subsequent reversal.[^mfi-increasing-181ca7133ba4a94c]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^mfi-increasing-181ca7133ba4a94c]

## Connections

- [MFI Increasing](../entities/mfi-increasing.md) — canonical feature documentation.
- [Money Flow Index](../concepts/money-flow-index.md) — family interpretation and related measurements.
- [MFI Overbought](mfi-overbought-8bac9302a7853946.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^mfi-increasing-181ca7133ba4a94c]
- [MFI Decreasing](mfi-decreasing-1f7e6381508de511.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^mfi-increasing-181ca7133ba4a94c]
- [MFI Oversold](mfi-oversold-f09196647b054737.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^mfi-increasing-181ca7133ba4a94c]
- [MFI Value](mfi-value-94604e5c071d7d82.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^mfi-increasing-181ca7133ba4a94c]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^mfi-increasing-181ca7133ba4a94c]

[^mfi-increasing-181ca7133ba4a94c]: [Original features/mfi-increasing.md](../../raw/mfi-increasing-181ca7133ba4a94c/features/mfi-increasing.md)
<!-- END GENERATED -->

## Human notes

