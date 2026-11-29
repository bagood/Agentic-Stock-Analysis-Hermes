---
type: source
title: Non Regular Average Trade Volume 1D — source card
description: 'Reference card for Non Regular Average Trade Volume 1D: definition, scale, history, availability, and interpretation.'
source_id: non-regular-average-trade-volume-1d-57e6074be655715b
corpus: technical-features
original_path: features/non-regular-average-trade-volume-1d.md
raw_file: raw/non-regular-average-trade-volume-1d-57e6074be655715b/features/non-regular-average-trade-volume-1d.md
content_sha256: de6a8d4dc9324737da3284fdc0bacac178652a3dac0ec03e351870f1b739ff07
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
- entities/non-regular-average-trade-volume-1d.md
concepts:
- concepts/non-regular-trading.md
sources:
- id: non-regular-average-trade-volume-1d-57e6074be655715b
  resource: ../../raw/non-regular-average-trade-volume-1d-57e6074be655715b/features/non-regular-average-trade-volume-1d.md
  title: features/non-regular-average-trade-volume-1d.md
---

# Non Regular Average Trade Volume 1D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Non Regular Average Trade Volume 1D**, in the **Non-regular trading** navigation family, as: Non Regular Volume / Non Regular Frequency[^non-regular-average-trade-volume-1d-57e6074be655715b]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | shares per trade[^non-regular-average-trade-volume-1d-57e6074be655715b] |
| Historical observations / parameters | 1 trading observation(s)[^non-regular-average-trade-volume-1d-57e6074be655715b] |
| Publication lag (sessions) | 1[^non-regular-average-trade-volume-1d-57e6074be655715b] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^non-regular-average-trade-volume-1d-57e6074be655715b]

## Interpretation notes

- Keep non-regular activity separate from regular-session activity. Shares, standardized activity, and average trade size describe activity without identifying buying or selling direction.[^non-regular-average-trade-volume-1d-57e6074be655715b]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^non-regular-average-trade-volume-1d-57e6074be655715b]

## Connections

- [Non Regular Average Trade Volume 1D](../entities/non-regular-average-trade-volume-1d.md) — canonical feature documentation.
- [Non-regular trading](../concepts/non-regular-trading.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-average-trade-volume-1d-57e6074be655715b]
- [Non Regular Average Trade Value 1D](non-regular-average-trade-value-1d-5599ec6f8de0875a.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-average-trade-volume-1d-57e6074be655715b]
- [Non Regular Volume Share 1D](non-regular-volume-share-1d-ea63f354adf3aa64.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-average-trade-volume-1d-57e6074be655715b]
- [Non Regular Value Share 1D](non-regular-value-share-1d-631d22ce29fc4c86.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^non-regular-average-trade-volume-1d-57e6074be655715b]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^non-regular-average-trade-volume-1d-57e6074be655715b]

[^non-regular-average-trade-volume-1d-57e6074be655715b]: [Original features/non-regular-average-trade-volume-1d.md](../../raw/non-regular-average-trade-volume-1d-57e6074be655715b/features/non-regular-average-trade-volume-1d.md)
<!-- END GENERATED -->

## Human notes

