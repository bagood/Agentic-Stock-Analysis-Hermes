---
type: source
title: Distance From 60D Low — source card
description: 'Reference card for Distance From 60D Low: definition, scale, history, availability, and interpretation.'
source_id: distance-from-60d-low-df4f4c9e39c70bee
corpus: technical-features
original_path: features/distance-from-60d-low.md
raw_file: raw/distance-from-60d-low-df4f4c9e39c70bee/features/distance-from-60d-low.md
content_sha256: b4cfe6dcf04bf409688a71f54f95a57424f0cb7080cc97287ad0a3c4b99f8994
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
- entities/distance-from-60d-low.md
concepts:
- concepts/historical-price-position.md
sources:
- id: distance-from-60d-low-df4f4c9e39c70bee
  resource: ../../raw/distance-from-60d-low-df4f4c9e39c70bee/features/distance-from-60d-low.md
  title: features/distance-from-60d-low.md
---

# Distance From 60D Low — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Distance From 60D Low**, in the **Historical price position** navigation family, as: (Close - min(Low,60)) / min(Low,60)[^distance-from-60d-low-df4f4c9e39c70bee]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^distance-from-60d-low-df4f4c9e39c70bee] |
| Historical observations / parameters | 60 trading observation(s)[^distance-from-60d-low-df4f4c9e39c70bee] |
| Publication lag (sessions) | 0[^distance-from-60d-low-df4f4c9e39c70bee] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^distance-from-60d-low-df4f4c9e39c70bee]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^distance-from-60d-low-df4f4c9e39c70bee]
- Use the stated historical extreme or rolling distribution as the reference. Proximity to an extreme or a large z-score alone does not establish a future reversal or breakout.[^distance-from-60d-low-df4f4c9e39c70bee]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^distance-from-60d-low-df4f4c9e39c70bee]

## Connections

- [Distance From 60D Low](../entities/distance-from-60d-low.md) — canonical feature documentation.
- [Historical price position](../concepts/historical-price-position.md) — family interpretation and related measurements.
- [Distance From 20D Low](distance-from-20d-low-e46a83ab61725463.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^distance-from-60d-low-df4f4c9e39c70bee]
- [Distance From 60D High](distance-from-60d-high-fddbebc4f63ea4b5.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^distance-from-60d-low-df4f4c9e39c70bee]
- [Distance From 20D High](distance-from-20d-high-a9d00df8a1572229.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^distance-from-60d-low-df4f4c9e39c70bee]
- [Price ZScore 60D](price-zscore-60d-69ae0b0af292341e.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^distance-from-60d-low-df4f4c9e39c70bee]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^distance-from-60d-low-df4f4c9e39c70bee]

[^distance-from-60d-low-df4f4c9e39c70bee]: [Original features/distance-from-60d-low.md](../../raw/distance-from-60d-low-df4f4c9e39c70bee/features/distance-from-60d-low.md)
<!-- END GENERATED -->

## Human notes

