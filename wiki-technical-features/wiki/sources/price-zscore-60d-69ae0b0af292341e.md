---
type: source
title: Price ZScore 60D — source card
description: 'Reference card for Price ZScore 60D: definition, scale, history, availability, and interpretation.'
source_id: price-zscore-60d-69ae0b0af292341e
corpus: technical-features
original_path: features/price-zscore-60d.md
raw_file: raw/price-zscore-60d-69ae0b0af292341e/features/price-zscore-60d.md
content_sha256: e531c84818d8f25a54bcbc56d2106ca908a226545797525d175eab8ffcf56c22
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
- entities/price-zscore-60d.md
concepts:
- concepts/historical-price-position.md
sources:
- id: price-zscore-60d-69ae0b0af292341e
  resource: ../../raw/price-zscore-60d-69ae0b0af292341e/features/price-zscore-60d.md
  title: features/price-zscore-60d.md
---

# Price ZScore 60D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Price ZScore 60D**, in the **Historical price position** navigation family, as: (Close - mean(Close,60)) / population std(Close,60)[^price-zscore-60d-69ae0b0af292341e]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | standard deviations[^price-zscore-60d-69ae0b0af292341e] |
| Historical observations / parameters | 60 trading observation(s)[^price-zscore-60d-69ae0b0af292341e] |
| Publication lag (sessions) | 0[^price-zscore-60d-69ae0b0af292341e] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^price-zscore-60d-69ae0b0af292341e]

## Interpretation notes

- Interpret the value in standardized units, not percentages. zscore uses rolling population standard deviation (ddof=0); a zero denominator produces null.[^price-zscore-60d-69ae0b0af292341e]
- Use the stated historical extreme or rolling distribution as the reference. Proximity to an extreme or a large z-score alone does not establish a future reversal or breakout.[^price-zscore-60d-69ae0b0af292341e]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^price-zscore-60d-69ae0b0af292341e]

## Connections

- [Price ZScore 60D](../entities/price-zscore-60d.md) — canonical feature documentation.
- [Historical price position](../concepts/historical-price-position.md) — family interpretation and related measurements.
- [Price ZScore 20D](price-zscore-20d-faf375113dd47eaa.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-zscore-60d-69ae0b0af292341e]
- [Distance From 60D High](distance-from-60d-high-fddbebc4f63ea4b5.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-zscore-60d-69ae0b0af292341e]
- [Distance From 60D Low](distance-from-60d-low-df4f4c9e39c70bee.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-zscore-60d-69ae0b0af292341e]
- [Distance From 20D Low](distance-from-20d-low-e46a83ab61725463.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-zscore-60d-69ae0b0af292341e]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^price-zscore-60d-69ae0b0af292341e]

[^price-zscore-60d-69ae0b0af292341e]: [Original features/price-zscore-60d.md](../../raw/price-zscore-60d-69ae0b0af292341e/features/price-zscore-60d.md)
<!-- END GENERATED -->

## Human notes

