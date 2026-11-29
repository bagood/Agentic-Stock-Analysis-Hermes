---
type: source
title: Aroon Up — source card
description: 'Reference card for Aroon Up: definition, scale, history, availability, and interpretation.'
source_id: aroon-up-4ccb9944dd1757d7
corpus: technical-features
original_path: features/aroon-up.md
raw_file: raw/aroon-up-4ccb9944dd1757d7/features/aroon-up.md
content_sha256: 06b5f86b47dd2d628dd781e967c476377555c83cd6103f1939faff9680369659
created: '2026-11-14T01:54:34Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T01:59:03Z'
coverage:
  complete: true
  total_lines: 34
  ranges:
  - - 1
    - 34
limitations:
- The card contains interpretation context, not observed market-data values or a complete backend implementation.
entities:
- entities/aroon-up.md
concepts:
- concepts/aroon.md
sources:
- id: aroon-up-4ccb9944dd1757d7
  resource: ../../raw/aroon-up-4ccb9944dd1757d7/features/aroon-up.md
  title: features/aroon-up.md
---

# Aroon Up — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Aroon Up**, in the **Aroon** navigation family, as: Recency of highest high[^aroon-up-4ccb9944dd1757d7]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | points; Up/Down 0..100, oscillator -100..100[^aroon-up-4ccb9944dd1757d7] |
| Historical observations / parameters | 25 trading observation(s)[^aroon-up-4ccb9944dd1757d7] |
| Publication lag (sessions) | 0[^aroon-up-4ccb9944dd1757d7] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^aroon-up-4ccb9944dd1757d7]

## Interpretation notes

- Use Up and Down for the two recency measures; use the oscillator for their difference. A position-change flag alone does not identify the new direction.[^aroon-up-4ccb9944dd1757d7]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^aroon-up-4ccb9944dd1757d7]

## Connections

- [Aroon Up](../entities/aroon-up.md) — canonical feature documentation.
- [Aroon](../concepts/aroon.md) — family interpretation and related measurements.
- [Aroon Up Trend](aroon-up-trend-88b10dcb5870cc43.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-up-4ccb9944dd1757d7]
- [Aroon Change Position](aroon-change-position-93a4d8838b68e3b9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-up-4ccb9944dd1757d7]
- [Aroon Down](aroon-down-e7840466633da876.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-up-4ccb9944dd1757d7]
- [Aroon Down Trend](aroon-down-trend-0dec05c3207ae472.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-up-4ccb9944dd1757d7]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^aroon-up-4ccb9944dd1757d7]

[^aroon-up-4ccb9944dd1757d7]: [Original features/aroon-up.md](../../raw/aroon-up-4ccb9944dd1757d7/features/aroon-up.md)
<!-- END GENERATED -->

## Human notes

