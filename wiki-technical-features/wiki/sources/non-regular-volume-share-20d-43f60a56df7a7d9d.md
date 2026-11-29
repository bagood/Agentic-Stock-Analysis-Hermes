---
type: source
title: Non Regular Volume Share 20D — source card
description: 'Reference card for Non Regular Volume Share 20D: definition, scale, history, availability, and interpretation.'
source_id: non-regular-volume-share-20d-43f60a56df7a7d9d
corpus: technical-features
original_path: features/non-regular-volume-share-20d.md
raw_file: raw/non-regular-volume-share-20d-43f60a56df7a7d9d/features/non-regular-volume-share-20d.md
content_sha256: 7d2f979d5b1bd4099bf9d4b02d57b900b8a30dc9b87effd48cefd80d67762fce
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
- entities/non-regular-volume-share-20d.md
concepts:
- concepts/non-regular-trading.md
sources:
- id: non-regular-volume-share-20d-43f60a56df7a7d9d
  resource: ../../raw/non-regular-volume-share-20d-43f60a56df7a7d9d/features/non-regular-volume-share-20d.md
  title: features/non-regular-volume-share-20d.md
---

# Non Regular Volume Share 20D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Non Regular Volume Share 20D**, in the **Non-regular trading** navigation family, as: sum(Non Regular Volume,20) / sum(Volume,20)[^non-regular-volume-share-20d-43f60a56df7a7d9d]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^non-regular-volume-share-20d-43f60a56df7a7d9d] |
| Historical observations / parameters | 20 trading observation(s)[^non-regular-volume-share-20d-43f60a56df7a7d9d] |
| Publication lag (sessions) | 1[^non-regular-volume-share-20d-43f60a56df7a7d9d] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^non-regular-volume-share-20d-43f60a56df7a7d9d]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^non-regular-volume-share-20d-43f60a56df7a7d9d]
- Keep non-regular activity separate from regular-session activity. Shares, standardized activity, and average trade size describe activity without identifying buying or selling direction.[^non-regular-volume-share-20d-43f60a56df7a7d9d]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^non-regular-volume-share-20d-43f60a56df7a7d9d]

## Connections

- [Non Regular Volume Share 20D](../entities/non-regular-volume-share-20d.md) — canonical feature documentation.
- [Non-regular trading](../concepts/non-regular-trading.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-volume-share-20d-43f60a56df7a7d9d]
- [Non Regular Volume Share 60D](non-regular-volume-share-60d-5e7237ec0eb504d8.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-volume-share-20d-43f60a56df7a7d9d]
- [Non Regular Volume Share 1D](non-regular-volume-share-1d-ea63f354adf3aa64.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-volume-share-20d-43f60a56df7a7d9d]
- [Non Regular Volume Share 5D](non-regular-volume-share-5d-7212883ab536c99f.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-volume-share-20d-43f60a56df7a7d9d]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^non-regular-volume-share-20d-43f60a56df7a7d9d]

[^non-regular-volume-share-20d-43f60a56df7a7d9d]: [Original features/non-regular-volume-share-20d.md](../../raw/non-regular-volume-share-20d-43f60a56df7a7d9d/features/non-regular-volume-share-20d.md)
<!-- END GENERATED -->

## Human notes

