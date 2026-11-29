---
type: source
title: Aroon Down Trend — source card
description: 'Reference card for Aroon Down Trend: definition, scale, history, availability, and interpretation.'
source_id: aroon-down-trend-0dec05c3207ae472
corpus: technical-features
original_path: features/aroon-down-trend.md
raw_file: raw/aroon-down-trend-0dec05c3207ae472/features/aroon-down-trend.md
content_sha256: 01318694f93f28a8c96f6a69d4de2a67977f624bc1cee9b242bfd0f404c0b337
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
- entities/aroon-down-trend.md
concepts:
- concepts/aroon.md
sources:
- id: aroon-down-trend-0dec05c3207ae472
  resource: ../../raw/aroon-down-trend-0dec05c3207ae472/features/aroon-down-trend.md
  title: features/aroon-down-trend.md
---

# Aroon Down Trend — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Aroon Down Trend**, in the **Aroon** navigation family, as: 1 when Aroon Down >= 70; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^aroon-down-trend-0dec05c3207ae472]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^aroon-down-trend-0dec05c3207ae472] |
| Historical observations / parameters | 25 trading observation(s)[^aroon-down-trend-0dec05c3207ae472] |
| Publication lag (sessions) | 0[^aroon-down-trend-0dec05c3207ae472] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^aroon-down-trend-0dec05c3207ae472]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^aroon-down-trend-0dec05c3207ae472]
- Use Up and Down for the two recency measures; use the oscillator for their difference. A position-change flag alone does not identify the new direction.[^aroon-down-trend-0dec05c3207ae472]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^aroon-down-trend-0dec05c3207ae472]

## Connections

- [Aroon Down Trend](../entities/aroon-down-trend.md) — canonical feature documentation.
- [Aroon](../concepts/aroon.md) — family interpretation and related measurements.
- [Aroon Down](aroon-down-e7840466633da876.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-down-trend-0dec05c3207ae472]
- [Aroon Up Trend](aroon-up-trend-88b10dcb5870cc43.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-down-trend-0dec05c3207ae472]
- [Aroon Change Position](aroon-change-position-93a4d8838b68e3b9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-down-trend-0dec05c3207ae472]
- [Aroon Up](aroon-up-4ccb9944dd1757d7.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-down-trend-0dec05c3207ae472]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^aroon-down-trend-0dec05c3207ae472]

[^aroon-down-trend-0dec05c3207ae472]: [Original features/aroon-down-trend.md](../../raw/aroon-down-trend-0dec05c3207ae472/features/aroon-down-trend.md)
<!-- END GENERATED -->

## Human notes

