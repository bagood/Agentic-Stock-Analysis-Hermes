---
type: source
title: Foreign Participation 5D — source card
description: 'Reference card for Foreign Participation 5D: definition, scale, history, availability, and interpretation.'
source_id: foreign-participation-5d-9a60304e21826089
corpus: technical-features
original_path: features/foreign-participation-5d.md
raw_file: raw/foreign-participation-5d-9a60304e21826089/features/foreign-participation-5d.md
content_sha256: 0d12aa23c6c63ac3b9c33064a4cbfb615ce063b87d90aa0962d2de7e8d2221a4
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
- entities/foreign-participation-5d.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-participation-5d-9a60304e21826089
  resource: ../../raw/foreign-participation-5d-9a60304e21826089/features/foreign-participation-5d.md
  title: features/foreign-participation-5d.md
---

# Foreign Participation 5D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Participation 5D**, in the **Foreign flow** navigation family, as: sum(Foreign Buy + Foreign Sell) / (2*sum(Volume)) over 5 observations[^foreign-participation-5d-9a60304e21826089]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^foreign-participation-5d-9a60304e21826089] |
| Historical observations / parameters | 5 trading observation(s)[^foreign-participation-5d-9a60304e21826089] |
| Publication lag (sessions) | 1[^foreign-participation-5d-9a60304e21826089] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-participation-5d-9a60304e21826089]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^foreign-participation-5d-9a60304e21826089]
- The denominator includes a factor of 2. Do not interpret this as the unhalved sum of buy share and sell share.[^foreign-participation-5d-9a60304e21826089]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-participation-5d-9a60304e21826089]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-participation-5d-9a60304e21826089]

## Connections

- [Foreign Participation 5D](../entities/foreign-participation-5d.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-participation-5d-9a60304e21826089]
- [Foreign Participation 20D](foreign-participation-20d-88b63e41f67941ce.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-participation-5d-9a60304e21826089]
- [Foreign Participation 1D](foreign-participation-1d-4be87d5fb32639d8.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-participation-5d-9a60304e21826089]
- [Foreign Participation 60D](foreign-participation-60d-5009075ad5e33bdb.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-participation-5d-9a60304e21826089]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-participation-5d-9a60304e21826089]

[^foreign-participation-5d-9a60304e21826089]: [Original features/foreign-participation-5d.md](../../raw/foreign-participation-5d-9a60304e21826089/features/foreign-participation-5d.md)
<!-- END GENERATED -->

## Human notes

