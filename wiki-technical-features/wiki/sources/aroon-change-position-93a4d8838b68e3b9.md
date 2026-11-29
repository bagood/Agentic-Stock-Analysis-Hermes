---
type: source
title: Aroon Change Position — source card
description: 'Reference card for Aroon Change Position: definition, scale, history, availability, and interpretation.'
source_id: aroon-change-position-93a4d8838b68e3b9
corpus: technical-features
original_path: features/aroon-change-position.md
raw_file: raw/aroon-change-position-93a4d8838b68e3b9/features/aroon-change-position.md
content_sha256: 10816e73ae6e2566e509c54d4a22238b7de315848c22d72407315190d4d4aacc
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
- entities/aroon-change-position.md
concepts:
- concepts/aroon.md
sources:
- id: aroon-change-position-93a4d8838b68e3b9
  resource: ../../raw/aroon-change-position-93a4d8838b68e3b9/features/aroon-change-position.md
  title: features/aroon-change-position.md
---

# Aroon Change Position — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Aroon Change Position**, in the **Aroon** navigation family, as: 1 when (Aroon Up >= Aroon Down) differs from previous row; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^aroon-change-position-93a4d8838b68e3b9]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^aroon-change-position-93a4d8838b68e3b9] |
| Historical observations / parameters | 25 plus previous state[^aroon-change-position-93a4d8838b68e3b9] |
| Publication lag (sessions) | 0[^aroon-change-position-93a4d8838b68e3b9] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^aroon-change-position-93a4d8838b68e3b9]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^aroon-change-position-93a4d8838b68e3b9]
- Use the corresponding level or state features to identify the direction of the change.[^aroon-change-position-93a4d8838b68e3b9]
- Use Up and Down for the two recency measures; use the oscillator for their difference. A position-change flag alone does not identify the new direction.[^aroon-change-position-93a4d8838b68e3b9]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^aroon-change-position-93a4d8838b68e3b9]

## Connections

- [Aroon Change Position](../entities/aroon-change-position.md) — canonical feature documentation.
- [Aroon](../concepts/aroon.md) — family interpretation and related measurements.
- [Aroon Up](aroon-up-4ccb9944dd1757d7.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-change-position-93a4d8838b68e3b9]
- [Aroon Down](aroon-down-e7840466633da876.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-change-position-93a4d8838b68e3b9]
- [Aroon Oscillator](aroon-oscillator-7b0a19983f67c0d1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-change-position-93a4d8838b68e3b9]
- [Aroon Down Trend](aroon-down-trend-0dec05c3207ae472.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-change-position-93a4d8838b68e3b9]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^aroon-change-position-93a4d8838b68e3b9]

[^aroon-change-position-93a4d8838b68e3b9]: [Original features/aroon-change-position.md](../../raw/aroon-change-position-93a4d8838b68e3b9/features/aroon-change-position.md)
<!-- END GENERATED -->

## Human notes

