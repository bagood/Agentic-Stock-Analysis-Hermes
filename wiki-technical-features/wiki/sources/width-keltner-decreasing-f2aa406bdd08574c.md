---
type: source
title: Width Keltner Decreasing — source card
description: 'Reference card for Width Keltner Decreasing: definition, scale, history, availability, and interpretation.'
source_id: width-keltner-decreasing-f2aa406bdd08574c
corpus: technical-features
original_path: features/width-keltner-decreasing.md
raw_file: raw/width-keltner-decreasing-f2aa406bdd08574c/features/width-keltner-decreasing.md
content_sha256: 609293db85d364d9412bf32b3c172b2ca8a65070839a3b0cdb87e526427b471f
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
- entities/width-keltner-decreasing.md
concepts:
- concepts/keltner-channel.md
sources:
- id: width-keltner-decreasing-f2aa406bdd08574c
  resource: ../../raw/width-keltner-decreasing-f2aa406bdd08574c/features/width-keltner-decreasing.md
  title: features/width-keltner-decreasing.md
---

# Width Keltner Decreasing — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Width Keltner Decreasing**, in the **Keltner channel** navigation family, as: 1 when normalized least-squares slope of previous 5 widths < 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^width-keltner-decreasing-f2aa406bdd08574c]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^width-keltner-decreasing-f2aa406bdd08574c] |
| Historical observations / parameters | EMA(20), ATR(10), multiplier 2; recursive history; plus prior 5-row slope[^width-keltner-decreasing-f2aa406bdd08574c] |
| Publication lag (sessions) | 0[^width-keltner-decreasing-f2aa406bdd08574c] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^width-keltner-decreasing-f2aa406bdd08574c]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^width-keltner-decreasing-f2aa406bdd08574c]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^width-keltner-decreasing-f2aa406bdd08574c]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^width-keltner-decreasing-f2aa406bdd08574c]

## Connections

- [Width Keltner Decreasing](../entities/width-keltner-decreasing.md) — canonical feature documentation.
- [Keltner channel](../concepts/keltner-channel.md) — family interpretation and related measurements.
- [Width Keltner Increasing](width-keltner-increasing-6aa69f914e635d11.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-keltner-decreasing-f2aa406bdd08574c]
- [Keltner Width](keltner-width-a428a53794cb52b8.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-keltner-decreasing-f2aa406bdd08574c]
- [Keltner Percent B](keltner-percent-b-8078b869e557a5c0.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-keltner-decreasing-f2aa406bdd08574c]
- [Keltner Overbought](keltner-overbought-865e14d5775f9db9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-keltner-decreasing-f2aa406bdd08574c]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^width-keltner-decreasing-f2aa406bdd08574c]

[^width-keltner-decreasing-f2aa406bdd08574c]: [Original features/width-keltner-decreasing.md](../../raw/width-keltner-decreasing-f2aa406bdd08574c/features/width-keltner-decreasing.md)
<!-- END GENERATED -->

## Human notes

