---
type: source
title: Foreign Buy Share 20D — source card
description: 'Reference card for Foreign Buy Share 20D: definition, scale, history, availability, and interpretation.'
source_id: foreign-buy-share-20d-b164e562c66cb34c
corpus: technical-features
original_path: features/foreign-buy-share-20d.md
raw_file: raw/foreign-buy-share-20d-b164e562c66cb34c/features/foreign-buy-share-20d.md
content_sha256: 1d287381508ac1cab37dcdb826bef12e7d8a93986b9420c6230b3b1fd4500c11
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
- entities/foreign-buy-share-20d.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-buy-share-20d-b164e562c66cb34c
  resource: ../../raw/foreign-buy-share-20d-b164e562c66cb34c/features/foreign-buy-share-20d.md
  title: features/foreign-buy-share-20d.md
---

# Foreign Buy Share 20D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Buy Share 20D**, in the **Foreign flow** navigation family, as: sum(Foreign Buy) / sum(Volume) over 20 observations[^foreign-buy-share-20d-b164e562c66cb34c]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^foreign-buy-share-20d-b164e562c66cb34c] |
| Historical observations / parameters | 20 trading observation(s)[^foreign-buy-share-20d-b164e562c66cb34c] |
| Publication lag (sessions) | 1[^foreign-buy-share-20d-b164e562c66cb34c] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-buy-share-20d-b164e562c66cb34c]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^foreign-buy-share-20d-b164e562c66cb34c]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-buy-share-20d-b164e562c66cb34c]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-buy-share-20d-b164e562c66cb34c]

## Connections

- [Foreign Buy Share 20D](../entities/foreign-buy-share-20d.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-buy-share-20d-b164e562c66cb34c]
- [Foreign Buy Share 10D](foreign-buy-share-10d-3d03593863278320.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-buy-share-20d-b164e562c66cb34c]
- [Foreign Buy Share 60D](foreign-buy-share-60d-5dcfec9ed3c09e25.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-buy-share-20d-b164e562c66cb34c]
- [Foreign Buy Share 5D](foreign-buy-share-5d-ba38cd83b3085239.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-buy-share-20d-b164e562c66cb34c]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-buy-share-20d-b164e562c66cb34c]

[^foreign-buy-share-20d-b164e562c66cb34c]: [Original features/foreign-buy-share-20d.md](../../raw/foreign-buy-share-20d-b164e562c66cb34c/features/foreign-buy-share-20d.md)
<!-- END GENERATED -->

## Human notes

