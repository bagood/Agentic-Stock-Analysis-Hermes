---
type: source
title: Price ZScore 20D — source card
description: 'Reference card for Price ZScore 20D: definition, scale, history, availability, and interpretation.'
source_id: price-zscore-20d-faf375113dd47eaa
corpus: technical-features
original_path: features/price-zscore-20d.md
raw_file: raw/price-zscore-20d-faf375113dd47eaa/features/price-zscore-20d.md
content_sha256: a53427e4a6eaca9d82c91a652881fb6d6b42069053fb38cc8238e1a33966f755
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
- entities/price-zscore-20d.md
concepts:
- concepts/historical-price-position.md
sources:
- id: price-zscore-20d-faf375113dd47eaa
  resource: ../../raw/price-zscore-20d-faf375113dd47eaa/features/price-zscore-20d.md
  title: features/price-zscore-20d.md
---

# Price ZScore 20D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Price ZScore 20D**, in the **Historical price position** navigation family, as: (Close - mean(Close,20)) / population std(Close,20)[^price-zscore-20d-faf375113dd47eaa]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | standard deviations[^price-zscore-20d-faf375113dd47eaa] |
| Historical observations / parameters | 20 trading observation(s)[^price-zscore-20d-faf375113dd47eaa] |
| Publication lag (sessions) | 0[^price-zscore-20d-faf375113dd47eaa] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^price-zscore-20d-faf375113dd47eaa]

## Interpretation notes

- Interpret the value in standardized units, not percentages. zscore uses rolling population standard deviation (ddof=0); a zero denominator produces null.[^price-zscore-20d-faf375113dd47eaa]
- Use the stated historical extreme or rolling distribution as the reference. Proximity to an extreme or a large z-score alone does not establish a future reversal or breakout.[^price-zscore-20d-faf375113dd47eaa]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^price-zscore-20d-faf375113dd47eaa]

## Connections

- [Price ZScore 20D](../entities/price-zscore-20d.md) — canonical feature documentation.
- [Historical price position](../concepts/historical-price-position.md) — family interpretation and related measurements.
- [Price ZScore 60D](price-zscore-60d-69ae0b0af292341e.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-zscore-20d-faf375113dd47eaa]
- [Distance From 20D Low](distance-from-20d-low-e46a83ab61725463.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-zscore-20d-faf375113dd47eaa]
- [Distance From 20D High](distance-from-20d-high-a9d00df8a1572229.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-zscore-20d-faf375113dd47eaa]
- [Distance From 60D High](distance-from-60d-high-fddbebc4f63ea4b5.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-zscore-20d-faf375113dd47eaa]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^price-zscore-20d-faf375113dd47eaa]

[^price-zscore-20d-faf375113dd47eaa]: [Original features/price-zscore-20d.md](../../raw/price-zscore-20d-faf375113dd47eaa/features/price-zscore-20d.md)
<!-- END GENERATED -->

## Human notes

