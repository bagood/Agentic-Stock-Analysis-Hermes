---
type: source
title: Foreign Participation 60D — source card
description: 'Reference card for Foreign Participation 60D: definition, scale, history, availability, and interpretation.'
source_id: foreign-participation-60d-5009075ad5e33bdb
corpus: technical-features
original_path: features/foreign-participation-60d.md
raw_file: raw/foreign-participation-60d-5009075ad5e33bdb/features/foreign-participation-60d.md
content_sha256: 8dc43c97301d83d4e12fd2212ffc324abcc3afba70ed8db21d9cf04f2e6ab266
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
- entities/foreign-participation-60d.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-participation-60d-5009075ad5e33bdb
  resource: ../../raw/foreign-participation-60d-5009075ad5e33bdb/features/foreign-participation-60d.md
  title: features/foreign-participation-60d.md
---

# Foreign Participation 60D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Participation 60D**, in the **Foreign flow** navigation family, as: sum(Foreign Buy + Foreign Sell) / (2*sum(Volume)) over 60 observations[^foreign-participation-60d-5009075ad5e33bdb]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^foreign-participation-60d-5009075ad5e33bdb] |
| Historical observations / parameters | 60 trading observation(s)[^foreign-participation-60d-5009075ad5e33bdb] |
| Publication lag (sessions) | 1[^foreign-participation-60d-5009075ad5e33bdb] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-participation-60d-5009075ad5e33bdb]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^foreign-participation-60d-5009075ad5e33bdb]
- The denominator includes a factor of 2. Do not interpret this as the unhalved sum of buy share and sell share.[^foreign-participation-60d-5009075ad5e33bdb]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-participation-60d-5009075ad5e33bdb]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-participation-60d-5009075ad5e33bdb]

## Connections

- [Foreign Participation 60D](../entities/foreign-participation-60d.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-participation-60d-5009075ad5e33bdb]
- [Foreign Participation 20D](foreign-participation-20d-88b63e41f67941ce.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-participation-60d-5009075ad5e33bdb]
- [Foreign Participation 5D](foreign-participation-5d-9a60304e21826089.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-participation-60d-5009075ad5e33bdb]
- [Foreign Participation 1D](foreign-participation-1d-4be87d5fb32639d8.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-participation-60d-5009075ad5e33bdb]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-participation-60d-5009075ad5e33bdb]

[^foreign-participation-60d-5009075ad5e33bdb]: [Original features/foreign-participation-60d.md](../../raw/foreign-participation-60d-5009075ad5e33bdb/features/foreign-participation-60d.md)
<!-- END GENERATED -->

## Human notes

