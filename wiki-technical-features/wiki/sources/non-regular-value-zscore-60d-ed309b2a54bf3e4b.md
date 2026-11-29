---
type: source
title: Non Regular Value ZScore 60D — source card
description: 'Reference card for Non Regular Value ZScore 60D: definition, scale, history, availability, and interpretation.'
source_id: non-regular-value-zscore-60d-ed309b2a54bf3e4b
corpus: technical-features
original_path: features/non-regular-value-zscore-60d.md
raw_file: raw/non-regular-value-zscore-60d-ed309b2a54bf3e4b/features/non-regular-value-zscore-60d.md
content_sha256: 237d16a5d93e005754a84669050cb0d3bfc55ed73fb3bf351bd0779e9b4e5152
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
- entities/non-regular-value-zscore-60d.md
concepts:
- concepts/non-regular-trading.md
sources:
- id: non-regular-value-zscore-60d-ed309b2a54bf3e4b
  resource: ../../raw/non-regular-value-zscore-60d-ed309b2a54bf3e4b/features/non-regular-value-zscore-60d.md
  title: features/non-regular-value-zscore-60d.md
---

# Non Regular Value ZScore 60D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Non Regular Value ZScore 60D**, in the **Non-regular trading** navigation family, as: zscore(Non Regular Value,60)[^non-regular-value-zscore-60d-ed309b2a54bf3e4b]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | standard deviations[^non-regular-value-zscore-60d-ed309b2a54bf3e4b] |
| Historical observations / parameters | 60 trading observation(s)[^non-regular-value-zscore-60d-ed309b2a54bf3e4b] |
| Publication lag (sessions) | 1[^non-regular-value-zscore-60d-ed309b2a54bf3e4b] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^non-regular-value-zscore-60d-ed309b2a54bf3e4b]

## Interpretation notes

- Interpret the value in standardized units, not percentages. zscore uses rolling population standard deviation (ddof=0); a zero denominator produces null.[^non-regular-value-zscore-60d-ed309b2a54bf3e4b]
- Keep non-regular activity separate from regular-session activity. Shares, standardized activity, and average trade size describe activity without identifying buying or selling direction.[^non-regular-value-zscore-60d-ed309b2a54bf3e4b]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^non-regular-value-zscore-60d-ed309b2a54bf3e4b]

## Connections

- [Non Regular Value ZScore 60D](../entities/non-regular-value-zscore-60d.md) — canonical feature documentation.
- [Non-regular trading](../concepts/non-regular-trading.md) — family interpretation and related measurements.
- [Non Regular Frequency ZScore 60D](non-regular-frequency-zscore-60d-b4def86e60e8c3a5.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-value-zscore-60d-ed309b2a54bf3e4b]
- [Non Regular Volume ZScore 60D](non-regular-volume-zscore-60d-9a5928b40a4b7721.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-value-zscore-60d-ed309b2a54bf3e4b]
- [Non Regular Value ZScore 5D](non-regular-value-zscore-5d-357e892d191456e8.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-value-zscore-60d-ed309b2a54bf3e4b]
- [Non Regular Value ZScore 20D](non-regular-value-zscore-20d-afbacbe5e9df7dec.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-value-zscore-60d-ed309b2a54bf3e4b]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^non-regular-value-zscore-60d-ed309b2a54bf3e4b]

[^non-regular-value-zscore-60d-ed309b2a54bf3e4b]: [Original features/non-regular-value-zscore-60d.md](../../raw/non-regular-value-zscore-60d-ed309b2a54bf3e4b/features/non-regular-value-zscore-60d.md)
<!-- END GENERATED -->

## Human notes

