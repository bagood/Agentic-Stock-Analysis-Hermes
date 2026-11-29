---
type: source
title: Foreign Sell Share 10D — source card
description: 'Reference card for Foreign Sell Share 10D: definition, scale, history, availability, and interpretation.'
source_id: foreign-sell-share-10d-9b9d11aafaa00076
corpus: technical-features
original_path: features/foreign-sell-share-10d.md
raw_file: raw/foreign-sell-share-10d-9b9d11aafaa00076/features/foreign-sell-share-10d.md
content_sha256: 0aeb824a655f1b4a401d3bed902ff8b2af11cf3b60c2e3afccf5e91b0ad66b31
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
- entities/foreign-sell-share-10d.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-sell-share-10d-9b9d11aafaa00076
  resource: ../../raw/foreign-sell-share-10d-9b9d11aafaa00076/features/foreign-sell-share-10d.md
  title: features/foreign-sell-share-10d.md
---

# Foreign Sell Share 10D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Sell Share 10D**, in the **Foreign flow** navigation family, as: sum(Foreign Sell) / sum(Volume) over 10 observations[^foreign-sell-share-10d-9b9d11aafaa00076]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^foreign-sell-share-10d-9b9d11aafaa00076] |
| Historical observations / parameters | 10 trading observation(s)[^foreign-sell-share-10d-9b9d11aafaa00076] |
| Publication lag (sessions) | 1[^foreign-sell-share-10d-9b9d11aafaa00076] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-sell-share-10d-9b9d11aafaa00076]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^foreign-sell-share-10d-9b9d11aafaa00076]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-sell-share-10d-9b9d11aafaa00076]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-sell-share-10d-9b9d11aafaa00076]

## Connections

- [Foreign Sell Share 10D](../entities/foreign-sell-share-10d.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-sell-share-10d-9b9d11aafaa00076]
- [Foreign Sell Share 60D](foreign-sell-share-60d-d98263506fbdfa45.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-sell-share-10d-9b9d11aafaa00076]
- [Foreign Sell Share 1D](foreign-sell-share-1d-9b38835e8a5c8799.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-sell-share-10d-9b9d11aafaa00076]
- [Foreign Sell Share 5D](foreign-sell-share-5d-3785a4a2cbe16587.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-sell-share-10d-9b9d11aafaa00076]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-sell-share-10d-9b9d11aafaa00076]

[^foreign-sell-share-10d-9b9d11aafaa00076]: [Original features/foreign-sell-share-10d.md](../../raw/foreign-sell-share-10d-9b9d11aafaa00076/features/foreign-sell-share-10d.md)
<!-- END GENERATED -->

## Human notes

