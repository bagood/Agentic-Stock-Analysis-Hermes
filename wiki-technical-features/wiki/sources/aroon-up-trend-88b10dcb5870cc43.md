---
type: source
title: Aroon Up Trend — source card
description: 'Reference card for Aroon Up Trend: definition, scale, history, availability, and interpretation.'
source_id: aroon-up-trend-88b10dcb5870cc43
corpus: technical-features
original_path: features/aroon-up-trend.md
raw_file: raw/aroon-up-trend-88b10dcb5870cc43/features/aroon-up-trend.md
content_sha256: c8f1814a38f72104c0bdc043fb36f43c6793e7fbb8fb01cbe7bd56d485b858a3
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
- entities/aroon-up-trend.md
concepts:
- concepts/aroon.md
sources:
- id: aroon-up-trend-88b10dcb5870cc43
  resource: ../../raw/aroon-up-trend-88b10dcb5870cc43/features/aroon-up-trend.md
  title: features/aroon-up-trend.md
---

# Aroon Up Trend — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Aroon Up Trend**, in the **Aroon** navigation family, as: 1 when Aroon Up >= 70; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^aroon-up-trend-88b10dcb5870cc43]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^aroon-up-trend-88b10dcb5870cc43] |
| Historical observations / parameters | 25 trading observation(s)[^aroon-up-trend-88b10dcb5870cc43] |
| Publication lag (sessions) | 0[^aroon-up-trend-88b10dcb5870cc43] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^aroon-up-trend-88b10dcb5870cc43]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^aroon-up-trend-88b10dcb5870cc43]
- Use Up and Down for the two recency measures; use the oscillator for their difference. A position-change flag alone does not identify the new direction.[^aroon-up-trend-88b10dcb5870cc43]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^aroon-up-trend-88b10dcb5870cc43]

## Connections

- [Aroon Up Trend](../entities/aroon-up-trend.md) — canonical feature documentation.
- [Aroon](../concepts/aroon.md) — family interpretation and related measurements.
- [Aroon Up](aroon-up-4ccb9944dd1757d7.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-up-trend-88b10dcb5870cc43]
- [Aroon Down Trend](aroon-down-trend-0dec05c3207ae472.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-up-trend-88b10dcb5870cc43]
- [Aroon Change Position](aroon-change-position-93a4d8838b68e3b9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-up-trend-88b10dcb5870cc43]
- [Aroon Down](aroon-down-e7840466633da876.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-up-trend-88b10dcb5870cc43]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^aroon-up-trend-88b10dcb5870cc43]

[^aroon-up-trend-88b10dcb5870cc43]: [Original features/aroon-up-trend.md](../../raw/aroon-up-trend-88b10dcb5870cc43/features/aroon-up-trend.md)
<!-- END GENERATED -->

## Human notes

