---
type: source
title: Keltner Overbought — source card
description: 'Reference card for Keltner Overbought: definition, scale, history, availability, and interpretation.'
source_id: keltner-overbought-865e14d5775f9db9
corpus: technical-features
original_path: features/keltner-overbought.md
raw_file: raw/keltner-overbought-865e14d5775f9db9/features/keltner-overbought.md
content_sha256: e9d9ce10a554b6f6d7fb209c18aace097b16311fb64e663b7d0ac6aada5e53b4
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
- entities/keltner-overbought.md
concepts:
- concepts/keltner-channel.md
sources:
- id: keltner-overbought-865e14d5775f9db9
  resource: ../../raw/keltner-overbought-865e14d5775f9db9/features/keltner-overbought.md
  title: features/keltner-overbought.md
---

# Keltner Overbought — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Keltner Overbought**, in the **Keltner channel** navigation family, as: 1 when Close >= upper band; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^keltner-overbought-865e14d5775f9db9]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^keltner-overbought-865e14d5775f9db9] |
| Historical observations / parameters | EMA(20), ATR(10), multiplier 2; recursive history[^keltner-overbought-865e14d5775f9db9] |
| Publication lag (sessions) | 0[^keltner-overbought-865e14d5775f9db9] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^keltner-overbought-865e14d5775f9db9]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^keltner-overbought-865e14d5775f9db9]
- The label records the stated threshold or band condition. It does not guarantee a reversal or supply a trade instruction.[^keltner-overbought-865e14d5775f9db9]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^keltner-overbought-865e14d5775f9db9]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^keltner-overbought-865e14d5775f9db9]

## Connections

- [Keltner Overbought](../entities/keltner-overbought.md) — canonical feature documentation.
- [Keltner channel](../concepts/keltner-channel.md) — family interpretation and related measurements.
- [Keltner Percent B](keltner-percent-b-8078b869e557a5c0.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^keltner-overbought-865e14d5775f9db9]
- [Width Keltner Increasing](width-keltner-increasing-6aa69f914e635d11.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^keltner-overbought-865e14d5775f9db9]
- [Width Keltner Decreasing](width-keltner-decreasing-f2aa406bdd08574c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^keltner-overbought-865e14d5775f9db9]
- [Keltner Oversold](keltner-oversold-664ff7487bbe20ac.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^keltner-overbought-865e14d5775f9db9]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^keltner-overbought-865e14d5775f9db9]

[^keltner-overbought-865e14d5775f9db9]: [Original features/keltner-overbought.md](../../raw/keltner-overbought-865e14d5775f9db9/features/keltner-overbought.md)
<!-- END GENERATED -->

## Human notes

