---
type: source
title: Non Regular Volume ZScore 5D — source card
description: 'Reference card for Non Regular Volume ZScore 5D: definition, scale, history, availability, and interpretation.'
source_id: non-regular-volume-zscore-5d-5d392c76cc8d22dc
corpus: technical-features
original_path: features/non-regular-volume-zscore-5d.md
raw_file: raw/non-regular-volume-zscore-5d-5d392c76cc8d22dc/features/non-regular-volume-zscore-5d.md
content_sha256: 64cc565d08a230d56db7de5474dac61dbade43f07a2ce138aa5249a209506f0b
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
- entities/non-regular-volume-zscore-5d.md
concepts:
- concepts/non-regular-trading.md
sources:
- id: non-regular-volume-zscore-5d-5d392c76cc8d22dc
  resource: ../../raw/non-regular-volume-zscore-5d-5d392c76cc8d22dc/features/non-regular-volume-zscore-5d.md
  title: features/non-regular-volume-zscore-5d.md
---

# Non Regular Volume ZScore 5D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Non Regular Volume ZScore 5D**, in the **Non-regular trading** navigation family, as: zscore(Non Regular Volume,5)[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | standard deviations[^non-regular-volume-zscore-5d-5d392c76cc8d22dc] |
| Historical observations / parameters | 5 trading observation(s)[^non-regular-volume-zscore-5d-5d392c76cc8d22dc] |
| Publication lag (sessions) | 1[^non-regular-volume-zscore-5d-5d392c76cc8d22dc] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]

## Interpretation notes

- Interpret the value in standardized units, not percentages. zscore uses rolling population standard deviation (ddof=0); a zero denominator produces null.[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]
- Keep non-regular activity separate from regular-session activity. Shares, standardized activity, and average trade size describe activity without identifying buying or selling direction.[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]

## Connections

- [Non Regular Volume ZScore 5D](../entities/non-regular-volume-zscore-5d.md) — canonical feature documentation.
- [Non-regular trading](../concepts/non-regular-trading.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]
- [Non Regular Volume ZScore 20D](non-regular-volume-zscore-20d-064134bd57176dd3.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]
- [Non Regular Volume ZScore 60D](non-regular-volume-zscore-60d-9a5928b40a4b7721.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]
- [Non Regular Frequency ZScore 5D](non-regular-frequency-zscore-5d-bb48d97897ce6d04.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]

[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]: [Original features/non-regular-volume-zscore-5d.md](../../raw/non-regular-volume-zscore-5d-5d392c76cc8d22dc/features/non-regular-volume-zscore-5d.md)
<!-- END GENERATED -->

## Human notes

