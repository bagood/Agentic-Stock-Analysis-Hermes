---
type: source
title: Width Keltner Increasing — source card
description: 'Reference card for Width Keltner Increasing: definition, scale, history, availability, and interpretation.'
source_id: width-keltner-increasing-6aa69f914e635d11
corpus: technical-features
original_path: features/width-keltner-increasing.md
raw_file: raw/width-keltner-increasing-6aa69f914e635d11/features/width-keltner-increasing.md
content_sha256: c71f42969b7ccdaecf3c03246ee026b4f3606024c5e87f765b17d080436dcc68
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
- entities/width-keltner-increasing.md
concepts:
- concepts/keltner-channel.md
sources:
- id: width-keltner-increasing-6aa69f914e635d11
  resource: ../../raw/width-keltner-increasing-6aa69f914e635d11/features/width-keltner-increasing.md
  title: features/width-keltner-increasing.md
---

# Width Keltner Increasing — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Width Keltner Increasing**, in the **Keltner channel** navigation family, as: 1 when normalized least-squares slope of previous 5 widths > 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^width-keltner-increasing-6aa69f914e635d11]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^width-keltner-increasing-6aa69f914e635d11] |
| Historical observations / parameters | EMA(20), ATR(10), multiplier 2; recursive history; plus prior 5-row slope[^width-keltner-increasing-6aa69f914e635d11] |
| Publication lag (sessions) | 0[^width-keltner-increasing-6aa69f914e635d11] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^width-keltner-increasing-6aa69f914e635d11]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^width-keltner-increasing-6aa69f914e635d11]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^width-keltner-increasing-6aa69f914e635d11]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^width-keltner-increasing-6aa69f914e635d11]

## Connections

- [Width Keltner Increasing](../entities/width-keltner-increasing.md) — canonical feature documentation.
- [Keltner channel](../concepts/keltner-channel.md) — family interpretation and related measurements.
- [Width Keltner Decreasing](width-keltner-decreasing-f2aa406bdd08574c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-keltner-increasing-6aa69f914e635d11]
- [Keltner Width](keltner-width-a428a53794cb52b8.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-keltner-increasing-6aa69f914e635d11]
- [Keltner Percent B](keltner-percent-b-8078b869e557a5c0.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-keltner-increasing-6aa69f914e635d11]
- [Keltner Overbought](keltner-overbought-865e14d5775f9db9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-keltner-increasing-6aa69f914e635d11]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^width-keltner-increasing-6aa69f914e635d11]

[^width-keltner-increasing-6aa69f914e635d11]: [Original features/width-keltner-increasing.md](../../raw/width-keltner-increasing-6aa69f914e635d11/features/width-keltner-increasing.md)
<!-- END GENERATED -->

## Human notes

