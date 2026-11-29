---
type: source
title: Foreign Participation 20D — source card
description: 'Reference card for Foreign Participation 20D: definition, scale, history, availability, and interpretation.'
source_id: foreign-participation-20d-88b63e41f67941ce
corpus: technical-features
original_path: features/foreign-participation-20d.md
raw_file: raw/foreign-participation-20d-88b63e41f67941ce/features/foreign-participation-20d.md
content_sha256: 6acda0aed770680db90dc0e0c3b05546e008ba4a9dfec3619c63bb514448e9c1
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
- entities/foreign-participation-20d.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-participation-20d-88b63e41f67941ce
  resource: ../../raw/foreign-participation-20d-88b63e41f67941ce/features/foreign-participation-20d.md
  title: features/foreign-participation-20d.md
---

# Foreign Participation 20D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Participation 20D**, in the **Foreign flow** navigation family, as: sum(Foreign Buy + Foreign Sell) / (2*sum(Volume)) over 20 observations[^foreign-participation-20d-88b63e41f67941ce]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^foreign-participation-20d-88b63e41f67941ce] |
| Historical observations / parameters | 20 trading observation(s)[^foreign-participation-20d-88b63e41f67941ce] |
| Publication lag (sessions) | 1[^foreign-participation-20d-88b63e41f67941ce] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-participation-20d-88b63e41f67941ce]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^foreign-participation-20d-88b63e41f67941ce]
- The denominator includes a factor of 2. Do not interpret this as the unhalved sum of buy share and sell share.[^foreign-participation-20d-88b63e41f67941ce]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-participation-20d-88b63e41f67941ce]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-participation-20d-88b63e41f67941ce]

## Connections

- [Foreign Participation 20D](../entities/foreign-participation-20d.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-participation-20d-88b63e41f67941ce]
- [Foreign Participation 5D](foreign-participation-5d-9a60304e21826089.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-participation-20d-88b63e41f67941ce]
- [Foreign Participation 1D](foreign-participation-1d-4be87d5fb32639d8.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-participation-20d-88b63e41f67941ce]
- [Foreign Participation 60D](foreign-participation-60d-5009075ad5e33bdb.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-participation-20d-88b63e41f67941ce]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-participation-20d-88b63e41f67941ce]

[^foreign-participation-20d-88b63e41f67941ce]: [Original features/foreign-participation-20d.md](../../raw/foreign-participation-20d-88b63e41f67941ce/features/foreign-participation-20d.md)
<!-- END GENERATED -->

## Human notes

