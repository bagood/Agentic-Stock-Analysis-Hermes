---
type: source
title: Keltner Width — source card
description: 'Reference card for Keltner Width: definition, scale, history, availability, and interpretation.'
source_id: keltner-width-a428a53794cb52b8
corpus: technical-features
original_path: features/keltner-width.md
raw_file: raw/keltner-width-a428a53794cb52b8/features/keltner-width.md
content_sha256: d3413e71248630b88b18f6f4beb90b0055df076bf974a379419db222c98e7e47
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
- entities/keltner-width.md
concepts:
- concepts/keltner-channel.md
sources:
- id: keltner-width-a428a53794cb52b8
  resource: ../../raw/keltner-width-a428a53794cb52b8/features/keltner-width.md
  title: features/keltner-width.md
---

# Keltner Width — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Keltner Width**, in the **Keltner channel** navigation family, as: (upper band - lower band) / centerline[^keltner-width-a428a53794cb52b8]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^keltner-width-a428a53794cb52b8] |
| Historical observations / parameters | EMA(20), ATR(10), multiplier 2; recursive history[^keltner-width-a428a53794cb52b8] |
| Publication lag (sessions) | 0[^keltner-width-a428a53794cb52b8] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^keltner-width-a428a53794cb52b8]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^keltner-width-a428a53794cb52b8]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^keltner-width-a428a53794cb52b8]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^keltner-width-a428a53794cb52b8]

## Connections

- [Keltner Width](../entities/keltner-width.md) — canonical feature documentation.
- [Keltner channel](../concepts/keltner-channel.md) — family interpretation and related measurements.
- [Width Keltner Increasing](width-keltner-increasing-6aa69f914e635d11.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^keltner-width-a428a53794cb52b8]
- [Width Keltner Decreasing](width-keltner-decreasing-f2aa406bdd08574c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^keltner-width-a428a53794cb52b8]
- [Keltner Percent B](keltner-percent-b-8078b869e557a5c0.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^keltner-width-a428a53794cb52b8]
- [Keltner Overbought](keltner-overbought-865e14d5775f9db9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^keltner-width-a428a53794cb52b8]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^keltner-width-a428a53794cb52b8]

[^keltner-width-a428a53794cb52b8]: [Original features/keltner-width.md](../../raw/keltner-width-a428a53794cb52b8/features/keltner-width.md)
<!-- END GENERATED -->

## Human notes

