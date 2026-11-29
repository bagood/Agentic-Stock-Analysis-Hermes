---
type: source
title: Non Regular Value Share 1D — source card
description: 'Reference card for Non Regular Value Share 1D: definition, scale, history, availability, and interpretation.'
source_id: non-regular-value-share-1d-631d22ce29fc4c86
corpus: technical-features
original_path: features/non-regular-value-share-1d.md
raw_file: raw/non-regular-value-share-1d-631d22ce29fc4c86/features/non-regular-value-share-1d.md
content_sha256: 3a9f02e421073c14b95e3a84625d2c354d7b5f5c2ad236e9a3f3b5be7325f0e8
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
- entities/non-regular-value-share-1d.md
concepts:
- concepts/non-regular-trading.md
sources:
- id: non-regular-value-share-1d-631d22ce29fc4c86
  resource: ../../raw/non-regular-value-share-1d-631d22ce29fc4c86/features/non-regular-value-share-1d.md
  title: features/non-regular-value-share-1d.md
---

# Non Regular Value Share 1D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Non Regular Value Share 1D**, in the **Non-regular trading** navigation family, as: sum(Non Regular Value,1) / sum(typical_price*Volume,1)[^non-regular-value-share-1d-631d22ce29fc4c86]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^non-regular-value-share-1d-631d22ce29fc4c86] |
| Historical observations / parameters | 1 trading observation(s)[^non-regular-value-share-1d-631d22ce29fc4c86] |
| Publication lag (sessions) | 1[^non-regular-value-share-1d-631d22ce29fc4c86] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^non-regular-value-share-1d-631d22ce29fc4c86]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^non-regular-value-share-1d-631d22ce29fc4c86]
- typical_price = (High + Low + Close) / 3. Preserve that price basis where it appears in the definition.[^non-regular-value-share-1d-631d22ce29fc4c86]
- Keep non-regular activity separate from regular-session activity. Shares, standardized activity, and average trade size describe activity without identifying buying or selling direction.[^non-regular-value-share-1d-631d22ce29fc4c86]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^non-regular-value-share-1d-631d22ce29fc4c86]

## Connections

- [Non Regular Value Share 1D](../entities/non-regular-value-share-1d.md) — canonical feature documentation.
- [Non-regular trading](../concepts/non-regular-trading.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-value-share-1d-631d22ce29fc4c86]
- [Non Regular Average Trade Value 1D](non-regular-average-trade-value-1d-5599ec6f8de0875a.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-value-share-1d-631d22ce29fc4c86]
- [Non Regular Volume Share 1D](non-regular-volume-share-1d-ea63f354adf3aa64.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-value-share-1d-631d22ce29fc4c86]
- [Non Regular Average Trade Volume 1D](non-regular-average-trade-volume-1d-57e6074be655715b.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-value-share-1d-631d22ce29fc4c86]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^non-regular-value-share-1d-631d22ce29fc4c86]

[^non-regular-value-share-1d-631d22ce29fc4c86]: [Original features/non-regular-value-share-1d.md](../../raw/non-regular-value-share-1d-631d22ce29fc4c86/features/non-regular-value-share-1d.md)
<!-- END GENERATED -->

## Human notes

