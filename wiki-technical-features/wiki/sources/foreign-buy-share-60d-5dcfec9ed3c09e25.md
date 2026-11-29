---
type: source
title: Foreign Buy Share 60D — source card
description: 'Reference card for Foreign Buy Share 60D: definition, scale, history, availability, and interpretation.'
source_id: foreign-buy-share-60d-5dcfec9ed3c09e25
corpus: technical-features
original_path: features/foreign-buy-share-60d.md
raw_file: raw/foreign-buy-share-60d-5dcfec9ed3c09e25/features/foreign-buy-share-60d.md
content_sha256: 1db3ec4a2f9cda281c850662ea39e853f46a0019cb9f774dd11fa48deb681179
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
- entities/foreign-buy-share-60d.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-buy-share-60d-5dcfec9ed3c09e25
  resource: ../../raw/foreign-buy-share-60d-5dcfec9ed3c09e25/features/foreign-buy-share-60d.md
  title: features/foreign-buy-share-60d.md
---

# Foreign Buy Share 60D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Buy Share 60D**, in the **Foreign flow** navigation family, as: sum(Foreign Buy) / sum(Volume) over 60 observations[^foreign-buy-share-60d-5dcfec9ed3c09e25]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^foreign-buy-share-60d-5dcfec9ed3c09e25] |
| Historical observations / parameters | 60 trading observation(s)[^foreign-buy-share-60d-5dcfec9ed3c09e25] |
| Publication lag (sessions) | 1[^foreign-buy-share-60d-5dcfec9ed3c09e25] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-buy-share-60d-5dcfec9ed3c09e25]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^foreign-buy-share-60d-5dcfec9ed3c09e25]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-buy-share-60d-5dcfec9ed3c09e25]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-buy-share-60d-5dcfec9ed3c09e25]

## Connections

- [Foreign Buy Share 60D](../entities/foreign-buy-share-60d.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-buy-share-60d-5dcfec9ed3c09e25]
- [Foreign Buy Share 10D](foreign-buy-share-10d-3d03593863278320.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-buy-share-60d-5dcfec9ed3c09e25]
- [Foreign Buy Share 5D](foreign-buy-share-5d-ba38cd83b3085239.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-buy-share-60d-5dcfec9ed3c09e25]
- [Foreign Buy Share 1D](foreign-buy-share-1d-6997ff7d950b627a.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-buy-share-60d-5dcfec9ed3c09e25]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-buy-share-60d-5dcfec9ed3c09e25]

[^foreign-buy-share-60d-5dcfec9ed3c09e25]: [Original features/foreign-buy-share-60d.md](../../raw/foreign-buy-share-60d-5dcfec9ed3c09e25/features/foreign-buy-share-60d.md)
<!-- END GENERATED -->

## Human notes

