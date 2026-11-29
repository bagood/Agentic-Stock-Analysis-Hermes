---
type: source
title: Aroon Oscillator — source card
description: 'Reference card for Aroon Oscillator: definition, scale, history, availability, and interpretation.'
source_id: aroon-oscillator-7b0a19983f67c0d1
corpus: technical-features
original_path: features/aroon-oscillator.md
raw_file: raw/aroon-oscillator-7b0a19983f67c0d1/features/aroon-oscillator.md
content_sha256: 69337fa7d6daaccb440c185aa6f905a3cc6f9b2c8c0303ddb5d7522c28497fd8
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
- entities/aroon-oscillator.md
concepts:
- concepts/aroon.md
sources:
- id: aroon-oscillator-7b0a19983f67c0d1
  resource: ../../raw/aroon-oscillator-7b0a19983f67c0d1/features/aroon-oscillator.md
  title: features/aroon-oscillator.md
---

# Aroon Oscillator — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Aroon Oscillator**, in the **Aroon** navigation family, as: Aroon Up - Aroon Down[^aroon-oscillator-7b0a19983f67c0d1]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | points; Up/Down 0..100, oscillator -100..100[^aroon-oscillator-7b0a19983f67c0d1] |
| Historical observations / parameters | 25 trading observation(s)[^aroon-oscillator-7b0a19983f67c0d1] |
| Publication lag (sessions) | 0[^aroon-oscillator-7b0a19983f67c0d1] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^aroon-oscillator-7b0a19983f67c0d1]

## Interpretation notes

- Use Up and Down for the two recency measures; use the oscillator for their difference. A position-change flag alone does not identify the new direction.[^aroon-oscillator-7b0a19983f67c0d1]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^aroon-oscillator-7b0a19983f67c0d1]

## Connections

- [Aroon Oscillator](../entities/aroon-oscillator.md) — canonical feature documentation.
- [Aroon](../concepts/aroon.md) — family interpretation and related measurements.
- [Aroon Up](aroon-up-4ccb9944dd1757d7.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-oscillator-7b0a19983f67c0d1]
- [Aroon Down](aroon-down-e7840466633da876.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-oscillator-7b0a19983f67c0d1]
- [Aroon Change Position](aroon-change-position-93a4d8838b68e3b9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-oscillator-7b0a19983f67c0d1]
- [Aroon Down Trend](aroon-down-trend-0dec05c3207ae472.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^aroon-oscillator-7b0a19983f67c0d1]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^aroon-oscillator-7b0a19983f67c0d1]

[^aroon-oscillator-7b0a19983f67c0d1]: [Original features/aroon-oscillator.md](../../raw/aroon-oscillator-7b0a19983f67c0d1/features/aroon-oscillator.md)
<!-- END GENERATED -->

## Human notes

