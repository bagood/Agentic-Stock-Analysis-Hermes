---
type: source
title: Keltner Percent B — source card
description: 'Reference card for Keltner Percent B: definition, scale, history, availability, and interpretation.'
source_id: keltner-percent-b-8078b869e557a5c0
corpus: technical-features
original_path: features/keltner-percent-b.md
raw_file: raw/keltner-percent-b-8078b869e557a5c0/features/keltner-percent-b.md
content_sha256: 42f9f29f75da1d5e2905c28b6518ab318f9e7b547a158672dd32b46fe531ef80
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
- entities/keltner-percent-b.md
concepts:
- concepts/keltner-channel.md
sources:
- id: keltner-percent-b-8078b869e557a5c0
  resource: ../../raw/keltner-percent-b-8078b869e557a5c0/features/keltner-percent-b.md
  title: features/keltner-percent-b.md
---

# Keltner Percent B — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Keltner Percent B**, in the **Keltner channel** navigation family, as: (Close - lower band) / (upper band - lower band)[^keltner-percent-b-8078b869e557a5c0]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | dimensionless ratio; may be outside 0..1[^keltner-percent-b-8078b869e557a5c0] |
| Historical observations / parameters | EMA(20), ATR(10), multiplier 2; recursive history[^keltner-percent-b-8078b869e557a5c0] |
| Publication lag (sessions) | 0[^keltner-percent-b-8078b869e557a5c0] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^keltner-percent-b-8078b869e557a5c0]

## Interpretation notes

- 0 means Close is at the lower band; 1 means it is at the upper band. Values below 0 or above 1 are allowed; do not clamp them or confuse this scale with oscillator points.[^keltner-percent-b-8078b869e557a5c0]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^keltner-percent-b-8078b869e557a5c0]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^keltner-percent-b-8078b869e557a5c0]

## Connections

- [Keltner Percent B](../entities/keltner-percent-b.md) — canonical feature documentation.
- [Keltner channel](../concepts/keltner-channel.md) — family interpretation and related measurements.
- [Width Keltner Increasing](width-keltner-increasing-6aa69f914e635d11.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^keltner-percent-b-8078b869e557a5c0]
- [Keltner Overbought](keltner-overbought-865e14d5775f9db9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^keltner-percent-b-8078b869e557a5c0]
- [Width Keltner Decreasing](width-keltner-decreasing-f2aa406bdd08574c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^keltner-percent-b-8078b869e557a5c0]
- [Keltner Oversold](keltner-oversold-664ff7487bbe20ac.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^keltner-percent-b-8078b869e557a5c0]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^keltner-percent-b-8078b869e557a5c0]

[^keltner-percent-b-8078b869e557a5c0]: [Original features/keltner-percent-b.md](../../raw/keltner-percent-b-8078b869e557a5c0/features/keltner-percent-b.md)
<!-- END GENERATED -->

## Human notes

