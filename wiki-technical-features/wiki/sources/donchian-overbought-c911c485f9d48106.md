---
type: source
title: Donchian Overbought — source card
description: 'Reference card for Donchian Overbought: definition, scale, history, availability, and interpretation.'
source_id: donchian-overbought-c911c485f9d48106
corpus: technical-features
original_path: features/donchian-overbought.md
raw_file: raw/donchian-overbought-c911c485f9d48106/features/donchian-overbought.md
content_sha256: d83ea07c876f92488ab5ff3e2fc6216c93f4929db8e6ba5802646ad55daa4a17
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
- entities/donchian-overbought.md
concepts:
- concepts/donchian-channel.md
sources:
- id: donchian-overbought-c911c485f9d48106
  resource: ../../raw/donchian-overbought-c911c485f9d48106/features/donchian-overbought.md
  title: features/donchian-overbought.md
---

# Donchian Overbought — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Donchian Overbought**, in the **Donchian channel** navigation family, as: 1 when Close >= upper band; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^donchian-overbought-c911c485f9d48106]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^donchian-overbought-c911c485f9d48106] |
| Historical observations / parameters | 20 trading observation(s)[^donchian-overbought-c911c485f9d48106] |
| Publication lag (sessions) | 0[^donchian-overbought-c911c485f9d48106] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^donchian-overbought-c911c485f9d48106]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^donchian-overbought-c911c485f9d48106]
- The label records the stated threshold or band condition. It does not guarantee a reversal or supply a trade instruction.[^donchian-overbought-c911c485f9d48106]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^donchian-overbought-c911c485f9d48106]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^donchian-overbought-c911c485f9d48106]

## Connections

- [Donchian Overbought](../entities/donchian-overbought.md) — canonical feature documentation.
- [Donchian channel](../concepts/donchian-channel.md) — family interpretation and related measurements.
- [Donchian Width](donchian-width-36acbe5cb5eb4dbf.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^donchian-overbought-c911c485f9d48106]
- [Donchian Oversold](donchian-oversold-8ef99972024a5eb1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^donchian-overbought-c911c485f9d48106]
- [Donchian Percent B](donchian-percent-b-da7c7e6cf4371517.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^donchian-overbought-c911c485f9d48106]
- [Width Donchian Increasing](width-donchian-increasing-73b58236af259c34.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^donchian-overbought-c911c485f9d48106]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^donchian-overbought-c911c485f9d48106]

[^donchian-overbought-c911c485f9d48106]: [Original features/donchian-overbought.md](../../raw/donchian-overbought-c911c485f9d48106/features/donchian-overbought.md)
<!-- END GENERATED -->

## Human notes

