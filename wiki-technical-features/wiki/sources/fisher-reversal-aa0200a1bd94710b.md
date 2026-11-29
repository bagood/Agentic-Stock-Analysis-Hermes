---
type: source
title: Fisher Reversal — source card
description: 'Reference card for Fisher Reversal: definition, scale, history, availability, and interpretation.'
source_id: fisher-reversal-aa0200a1bd94710b
corpus: technical-features
original_path: features/fisher-reversal.md
raw_file: raw/fisher-reversal-aa0200a1bd94710b/features/fisher-reversal.md
content_sha256: d04abb9ac1798cf0aa6810a76b3cf3ac82f42e803f793f3e09e15e8a68ed2449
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
- entities/fisher-reversal.md
concepts:
- concepts/fisher-transform.md
sources:
- id: fisher-reversal-aa0200a1bd94710b
  resource: ../../raw/fisher-reversal-aa0200a1bd94710b/features/fisher-reversal.md
  title: features/fisher-reversal.md
---

# Fisher Reversal — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Fisher Reversal**, in the **Fisher transform** navigation family, as: 1 when (Fisher >= trigger) differs from previous row; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^fisher-reversal-aa0200a1bd94710b]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^fisher-reversal-aa0200a1bd94710b] |
| Historical observations / parameters | 10 plus previous state[^fisher-reversal-aa0200a1bd94710b] |
| Publication lag (sessions) | 0[^fisher-reversal-aa0200a1bd94710b] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^fisher-reversal-aa0200a1bd94710b]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^fisher-reversal-aa0200a1bd94710b]
- Use the corresponding level or state features to identify the direction of the change.[^fisher-reversal-aa0200a1bd94710b]
- Distinguish the transform, previous-value trigger, spread, and change. A reversal flag identifies a comparison change without specifying the new direction.[^fisher-reversal-aa0200a1bd94710b]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^fisher-reversal-aa0200a1bd94710b]

## Connections

- [Fisher Reversal](../entities/fisher-reversal.md) — canonical feature documentation.
- [Fisher transform](../concepts/fisher-transform.md) — family interpretation and related measurements.
- [Fisher Transform](fisher-transform-44035031608bb6fb.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-reversal-aa0200a1bd94710b]
- [Fisher Transform Trigger](fisher-transform-trigger-a78ad92c576aeeb1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-reversal-aa0200a1bd94710b]
- [Fisher Spread](fisher-spread-68fa67422e42a1b9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-reversal-aa0200a1bd94710b]
- [Fisher Change 5D](fisher-change-5d-6f2cd504dc92e494.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-reversal-aa0200a1bd94710b]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^fisher-reversal-aa0200a1bd94710b]

[^fisher-reversal-aa0200a1bd94710b]: [Original features/fisher-reversal.md](../../raw/fisher-reversal-aa0200a1bd94710b/features/fisher-reversal.md)
<!-- END GENERATED -->

## Human notes

