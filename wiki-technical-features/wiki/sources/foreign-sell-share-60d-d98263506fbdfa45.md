---
type: source
title: Foreign Sell Share 60D — source card
description: 'Reference card for Foreign Sell Share 60D: definition, scale, history, availability, and interpretation.'
source_id: foreign-sell-share-60d-d98263506fbdfa45
corpus: technical-features
original_path: features/foreign-sell-share-60d.md
raw_file: raw/foreign-sell-share-60d-d98263506fbdfa45/features/foreign-sell-share-60d.md
content_sha256: 5ab399953c07b45cb444c4debb3895fbd0a8e1e168fad3e766c0135162a54386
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
- entities/foreign-sell-share-60d.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-sell-share-60d-d98263506fbdfa45
  resource: ../../raw/foreign-sell-share-60d-d98263506fbdfa45/features/foreign-sell-share-60d.md
  title: features/foreign-sell-share-60d.md
---

# Foreign Sell Share 60D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Sell Share 60D**, in the **Foreign flow** navigation family, as: sum(Foreign Sell) / sum(Volume) over 60 observations[^foreign-sell-share-60d-d98263506fbdfa45]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^foreign-sell-share-60d-d98263506fbdfa45] |
| Historical observations / parameters | 60 trading observation(s)[^foreign-sell-share-60d-d98263506fbdfa45] |
| Publication lag (sessions) | 1[^foreign-sell-share-60d-d98263506fbdfa45] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-sell-share-60d-d98263506fbdfa45]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^foreign-sell-share-60d-d98263506fbdfa45]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-sell-share-60d-d98263506fbdfa45]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-sell-share-60d-d98263506fbdfa45]

## Connections

- [Foreign Sell Share 60D](../entities/foreign-sell-share-60d.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-sell-share-60d-d98263506fbdfa45]
- [Foreign Sell Share 10D](foreign-sell-share-10d-9b9d11aafaa00076.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-sell-share-60d-d98263506fbdfa45]
- [Foreign Sell Share 1D](foreign-sell-share-1d-9b38835e8a5c8799.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-sell-share-60d-d98263506fbdfa45]
- [Foreign Sell Share 5D](foreign-sell-share-5d-3785a4a2cbe16587.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-sell-share-60d-d98263506fbdfa45]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-sell-share-60d-d98263506fbdfa45]

[^foreign-sell-share-60d-d98263506fbdfa45]: [Original features/foreign-sell-share-60d.md](../../raw/foreign-sell-share-60d-d98263506fbdfa45/features/foreign-sell-share-60d.md)
<!-- END GENERATED -->

## Human notes

