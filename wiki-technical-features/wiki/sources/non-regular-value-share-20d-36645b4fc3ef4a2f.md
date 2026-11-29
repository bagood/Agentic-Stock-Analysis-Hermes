---
type: source
title: Non Regular Value Share 20D — source card
description: 'Reference card for Non Regular Value Share 20D: definition, scale, history, availability, and interpretation.'
source_id: non-regular-value-share-20d-36645b4fc3ef4a2f
corpus: technical-features
original_path: features/non-regular-value-share-20d.md
raw_file: raw/non-regular-value-share-20d-36645b4fc3ef4a2f/features/non-regular-value-share-20d.md
content_sha256: cc90c46303f9c6161c0f2f215219005e4ee522f283f7d7da3b2b9c2a0cd6b273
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
- entities/non-regular-value-share-20d.md
concepts:
- concepts/non-regular-trading.md
sources:
- id: non-regular-value-share-20d-36645b4fc3ef4a2f
  resource: ../../raw/non-regular-value-share-20d-36645b4fc3ef4a2f/features/non-regular-value-share-20d.md
  title: features/non-regular-value-share-20d.md
---

# Non Regular Value Share 20D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Non Regular Value Share 20D**, in the **Non-regular trading** navigation family, as: sum(Non Regular Value,20) / sum(typical_price*Volume,20)[^non-regular-value-share-20d-36645b4fc3ef4a2f]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^non-regular-value-share-20d-36645b4fc3ef4a2f] |
| Historical observations / parameters | 20 trading observation(s)[^non-regular-value-share-20d-36645b4fc3ef4a2f] |
| Publication lag (sessions) | 1[^non-regular-value-share-20d-36645b4fc3ef4a2f] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^non-regular-value-share-20d-36645b4fc3ef4a2f]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^non-regular-value-share-20d-36645b4fc3ef4a2f]
- typical_price = (High + Low + Close) / 3. Preserve that price basis where it appears in the definition.[^non-regular-value-share-20d-36645b4fc3ef4a2f]
- Keep non-regular activity separate from regular-session activity. Shares, standardized activity, and average trade size describe activity without identifying buying or selling direction.[^non-regular-value-share-20d-36645b4fc3ef4a2f]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^non-regular-value-share-20d-36645b4fc3ef4a2f]

## Connections

- [Non Regular Value Share 20D](../entities/non-regular-value-share-20d.md) — canonical feature documentation.
- [Non-regular trading](../concepts/non-regular-trading.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-value-share-20d-36645b4fc3ef4a2f]
- [Non Regular Value Share 1D](non-regular-value-share-1d-631d22ce29fc4c86.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-value-share-20d-36645b4fc3ef4a2f]
- [Non Regular Value Share 5D](non-regular-value-share-5d-7ddd36cef97a5170.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-value-share-20d-36645b4fc3ef4a2f]
- [Non Regular Value Share 60D](non-regular-value-share-60d-bc4e28f114ae5c0f.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-value-share-20d-36645b4fc3ef4a2f]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^non-regular-value-share-20d-36645b4fc3ef4a2f]

[^non-regular-value-share-20d-36645b4fc3ef4a2f]: [Original features/non-regular-value-share-20d.md](../../raw/non-regular-value-share-20d-36645b4fc3ef4a2f/features/non-regular-value-share-20d.md)
<!-- END GENERATED -->

## Human notes

