---
type: source
title: Donchian Oversold — source card
description: 'Reference card for Donchian Oversold: definition, scale, history, availability, and interpretation.'
source_id: donchian-oversold-8ef99972024a5eb1
corpus: technical-features
original_path: features/donchian-oversold.md
raw_file: raw/donchian-oversold-8ef99972024a5eb1/features/donchian-oversold.md
content_sha256: b34e15cc766fc72158ee94533b9aa709f1b5bf02ab44883d7213cd6df6fee413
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
- entities/donchian-oversold.md
concepts:
- concepts/donchian-channel.md
sources:
- id: donchian-oversold-8ef99972024a5eb1
  resource: ../../raw/donchian-oversold-8ef99972024a5eb1/features/donchian-oversold.md
  title: features/donchian-oversold.md
---

# Donchian Oversold — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Donchian Oversold**, in the **Donchian channel** navigation family, as: 1 when Close <= lower band; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^donchian-oversold-8ef99972024a5eb1]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^donchian-oversold-8ef99972024a5eb1] |
| Historical observations / parameters | 20 trading observation(s)[^donchian-oversold-8ef99972024a5eb1] |
| Publication lag (sessions) | 0[^donchian-oversold-8ef99972024a5eb1] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^donchian-oversold-8ef99972024a5eb1]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^donchian-oversold-8ef99972024a5eb1]
- The label records the stated threshold or band condition. It does not guarantee a reversal or supply a trade instruction.[^donchian-oversold-8ef99972024a5eb1]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^donchian-oversold-8ef99972024a5eb1]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^donchian-oversold-8ef99972024a5eb1]

## Connections

- [Donchian Oversold](../entities/donchian-oversold.md) — canonical feature documentation.
- [Donchian channel](../concepts/donchian-channel.md) — family interpretation and related measurements.
- [Donchian Width](donchian-width-36acbe5cb5eb4dbf.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^donchian-oversold-8ef99972024a5eb1]
- [Donchian Overbought](donchian-overbought-c911c485f9d48106.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^donchian-oversold-8ef99972024a5eb1]
- [Donchian Percent B](donchian-percent-b-da7c7e6cf4371517.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^donchian-oversold-8ef99972024a5eb1]
- [Width Donchian Increasing](width-donchian-increasing-73b58236af259c34.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^donchian-oversold-8ef99972024a5eb1]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^donchian-oversold-8ef99972024a5eb1]

[^donchian-oversold-8ef99972024a5eb1]: [Original features/donchian-oversold.md](../../raw/donchian-oversold-8ef99972024a5eb1/features/donchian-oversold.md)
<!-- END GENERATED -->

## Human notes

