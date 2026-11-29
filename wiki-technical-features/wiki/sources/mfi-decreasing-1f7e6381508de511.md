---
type: source
title: MFI Decreasing — source card
description: 'Reference card for MFI Decreasing: definition, scale, history, availability, and interpretation.'
source_id: mfi-decreasing-1f7e6381508de511
corpus: technical-features
original_path: features/mfi-decreasing.md
raw_file: raw/mfi-decreasing-1f7e6381508de511/features/mfi-decreasing.md
content_sha256: bf148d027703c1868c6557e462a69a2bd42a56b039a47ef43102fbb8a3d20a31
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
- entities/mfi-decreasing.md
concepts:
- concepts/money-flow-index.md
sources:
- id: mfi-decreasing-1f7e6381508de511
  resource: ../../raw/mfi-decreasing-1f7e6381508de511/features/mfi-decreasing.md
  title: features/mfi-decreasing.md
---

# MFI Decreasing — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **MFI Decreasing**, in the **Money Flow Index** navigation family, as: 1 when normalized least-squares slope of previous 5 MFI observations < 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^mfi-decreasing-1f7e6381508de511]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^mfi-decreasing-1f7e6381508de511] |
| Historical observations / parameters | MFI(14) plus prior 5-row slope[^mfi-decreasing-1f7e6381508de511] |
| Publication lag (sessions) | 0[^mfi-decreasing-1f7e6381508de511] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^mfi-decreasing-1f7e6381508de511]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^mfi-decreasing-1f7e6381508de511]
- Distinguish MFI level, threshold flags, and slopes of prior observations. A threshold flag alone does not establish a subsequent reversal.[^mfi-decreasing-1f7e6381508de511]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^mfi-decreasing-1f7e6381508de511]

## Connections

- [MFI Decreasing](../entities/mfi-decreasing.md) — canonical feature documentation.
- [Money Flow Index](../concepts/money-flow-index.md) — family interpretation and related measurements.
- [MFI Overbought](mfi-overbought-8bac9302a7853946.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^mfi-decreasing-1f7e6381508de511]
- [MFI Oversold](mfi-oversold-f09196647b054737.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^mfi-decreasing-1f7e6381508de511]
- [MFI Increasing](mfi-increasing-181ca7133ba4a94c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^mfi-decreasing-1f7e6381508de511]
- [MFI Value](mfi-value-94604e5c071d7d82.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^mfi-decreasing-1f7e6381508de511]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^mfi-decreasing-1f7e6381508de511]

[^mfi-decreasing-1f7e6381508de511]: [Original features/mfi-decreasing.md](../../raw/mfi-decreasing-1f7e6381508de511/features/mfi-decreasing.md)
<!-- END GENERATED -->

## Human notes

