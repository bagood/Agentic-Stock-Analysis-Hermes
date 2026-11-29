---
type: source
title: Non Regular Value Share 60D — source card
description: 'Reference card for Non Regular Value Share 60D: definition, scale, history, availability, and interpretation.'
source_id: non-regular-value-share-60d-bc4e28f114ae5c0f
corpus: technical-features
original_path: features/non-regular-value-share-60d.md
raw_file: raw/non-regular-value-share-60d-bc4e28f114ae5c0f/features/non-regular-value-share-60d.md
content_sha256: 6dfd091cab44ecce053531cdd546f74c5f8a16b991dbf96f921f4635d9537ea5
created: '2026-11-14T01:54:34Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T01:59:03Z'
coverage:
  complete: true
  total_lines: 36
  ranges:
  - - 1
    - 36
limitations:
- The card contains interpretation context, not observed market-data values or a complete backend implementation.
entities:
- entities/non-regular-value-share-60d.md
concepts:
- concepts/non-regular-trading.md
sources:
- id: non-regular-value-share-60d-bc4e28f114ae5c0f
  resource: ../../raw/non-regular-value-share-60d-bc4e28f114ae5c0f/features/non-regular-value-share-60d.md
  title: features/non-regular-value-share-60d.md
---

# Non Regular Value Share 60D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Non Regular Value Share 60D**, in the **Non-regular trading** navigation family, as: sum(Non Regular Value,60) / sum(typical_price*Volume,60)[^non-regular-value-share-60d-bc4e28f114ae5c0f]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^non-regular-value-share-60d-bc4e28f114ae5c0f] |
| Historical observations / parameters | 60 trading observation(s)[^non-regular-value-share-60d-bc4e28f114ae5c0f] |
| Publication lag (sessions) | 1[^non-regular-value-share-60d-bc4e28f114ae5c0f] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^non-regular-value-share-60d-bc4e28f114ae5c0f]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^non-regular-value-share-60d-bc4e28f114ae5c0f]
- typical_price = (High + Low + Close) / 3. Preserve that price basis where it appears in the definition.[^non-regular-value-share-60d-bc4e28f114ae5c0f]
- Keep non-regular activity separate from regular-session activity. Shares, standardized activity, and average trade size describe activity without identifying buying or selling direction.[^non-regular-value-share-60d-bc4e28f114ae5c0f]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^non-regular-value-share-60d-bc4e28f114ae5c0f]

## Connections

- [Non Regular Value Share 60D](../entities/non-regular-value-share-60d.md) — canonical feature documentation.
- [Non-regular trading](../concepts/non-regular-trading.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-value-share-60d-bc4e28f114ae5c0f]
- [Non Regular Value ZScore 60D](non-regular-value-zscore-60d-ed309b2a54bf3e4b.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-value-share-60d-bc4e28f114ae5c0f]
- [Non Regular Value Share 20D](non-regular-value-share-20d-36645b4fc3ef4a2f.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-value-share-60d-bc4e28f114ae5c0f]
- [Non Regular Volume Share 60D](non-regular-volume-share-60d-5e7237ec0eb504d8.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-value-share-60d-bc4e28f114ae5c0f]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^non-regular-value-share-60d-bc4e28f114ae5c0f]

[^non-regular-value-share-60d-bc4e28f114ae5c0f]: [Original features/non-regular-value-share-60d.md](../../raw/non-regular-value-share-60d-bc4e28f114ae5c0f/features/non-regular-value-share-60d.md)
<!-- END GENERATED -->

## Human notes

