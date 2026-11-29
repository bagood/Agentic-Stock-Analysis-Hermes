---
type: source
title: Keltner Oversold — source card
description: 'Reference card for Keltner Oversold: definition, scale, history, availability, and interpretation.'
source_id: keltner-oversold-664ff7487bbe20ac
corpus: technical-features
original_path: features/keltner-oversold.md
raw_file: raw/keltner-oversold-664ff7487bbe20ac/features/keltner-oversold.md
content_sha256: c223c0eaf5aaa127d43e3f5241c8fe95832944990cc073bef832d4067430c643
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
- entities/keltner-oversold.md
concepts:
- concepts/keltner-channel.md
sources:
- id: keltner-oversold-664ff7487bbe20ac
  resource: ../../raw/keltner-oversold-664ff7487bbe20ac/features/keltner-oversold.md
  title: features/keltner-oversold.md
---

# Keltner Oversold — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Keltner Oversold**, in the **Keltner channel** navigation family, as: 1 when Close <= lower band; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^keltner-oversold-664ff7487bbe20ac]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^keltner-oversold-664ff7487bbe20ac] |
| Historical observations / parameters | EMA(20), ATR(10), multiplier 2; recursive history[^keltner-oversold-664ff7487bbe20ac] |
| Publication lag (sessions) | 0[^keltner-oversold-664ff7487bbe20ac] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^keltner-oversold-664ff7487bbe20ac]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^keltner-oversold-664ff7487bbe20ac]
- The label records the stated threshold or band condition. It does not guarantee a reversal or supply a trade instruction.[^keltner-oversold-664ff7487bbe20ac]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^keltner-oversold-664ff7487bbe20ac]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^keltner-oversold-664ff7487bbe20ac]

## Connections

- [Keltner Oversold](../entities/keltner-oversold.md) — canonical feature documentation.
- [Keltner channel](../concepts/keltner-channel.md) — family interpretation and related measurements.
- [Keltner Percent B](keltner-percent-b-8078b869e557a5c0.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^keltner-oversold-664ff7487bbe20ac]
- [Width Keltner Increasing](width-keltner-increasing-6aa69f914e635d11.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^keltner-oversold-664ff7487bbe20ac]
- [Keltner Overbought](keltner-overbought-865e14d5775f9db9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^keltner-oversold-664ff7487bbe20ac]
- [Width Keltner Decreasing](width-keltner-decreasing-f2aa406bdd08574c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^keltner-oversold-664ff7487bbe20ac]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^keltner-oversold-664ff7487bbe20ac]

[^keltner-oversold-664ff7487bbe20ac]: [Original features/keltner-oversold.md](../../raw/keltner-oversold-664ff7487bbe20ac/features/keltner-oversold.md)
<!-- END GENERATED -->

## Human notes

