---
type: source
title: Foreign Accumulation Day Share 20D — source card
description: 'Reference card for Foreign Accumulation Day Share 20D: definition, scale, history, availability, and interpretation.'
source_id: foreign-accumulation-day-share-20d-101c071ac5b98568
corpus: technical-features
original_path: features/foreign-accumulation-day-share-20d.md
raw_file: raw/foreign-accumulation-day-share-20d-101c071ac5b98568/features/foreign-accumulation-day-share-20d.md
content_sha256: 321b985bf5b9727df0c140c3bcc9a1396869b68c403909ea1f19d2e6547626e3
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
- entities/foreign-accumulation-day-share-20d.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-accumulation-day-share-20d-101c071ac5b98568
  resource: ../../raw/foreign-accumulation-day-share-20d-101c071ac5b98568/features/foreign-accumulation-day-share-20d.md
  title: features/foreign-accumulation-day-share-20d.md
---

# Foreign Accumulation Day Share 20D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Accumulation Day Share 20D**, in the **Foreign flow** navigation family, as: mean(1[Foreign Buy > Foreign Sell],20)[^foreign-accumulation-day-share-20d-101c071ac5b98568]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | fraction 0..1[^foreign-accumulation-day-share-20d-101c071ac5b98568] |
| Historical observations / parameters | 20 trading observation(s)[^foreign-accumulation-day-share-20d-101c071ac5b98568] |
| Publication lag (sessions) | 1[^foreign-accumulation-day-share-20d-101c071ac5b98568] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-accumulation-day-share-20d-101c071ac5b98568]

## Interpretation notes

- Read 0.60 as a 60% share. Keep the definition’s basis: a share of days and a share of volume are different measures.[^foreign-accumulation-day-share-20d-101c071ac5b98568]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-accumulation-day-share-20d-101c071ac5b98568]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-accumulation-day-share-20d-101c071ac5b98568]

## Connections

- [Foreign Accumulation Day Share 20D](../entities/foreign-accumulation-day-share-20d.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Foreign Accumulation Day Share 60D](foreign-accumulation-day-share-60d-cb5d5e54cdc6a3e1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-accumulation-day-share-20d-101c071ac5b98568]
- [Foreign Accumulation Day Share 10D](foreign-accumulation-day-share-10d-93a92c2ebcb9b948.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-accumulation-day-share-20d-101c071ac5b98568]
- [Foreign Accumulation Day Share 5D](foreign-accumulation-day-share-5d-3b120f55e2538033.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-accumulation-day-share-20d-101c071ac5b98568]
- [Foreign Sell Share 20D](foreign-sell-share-20d-f7e25b3fdafd874a.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-accumulation-day-share-20d-101c071ac5b98568]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-accumulation-day-share-20d-101c071ac5b98568]

[^foreign-accumulation-day-share-20d-101c071ac5b98568]: [Original features/foreign-accumulation-day-share-20d.md](../../raw/foreign-accumulation-day-share-20d-101c071ac5b98568/features/foreign-accumulation-day-share-20d.md)
<!-- END GENERATED -->

## Human notes

