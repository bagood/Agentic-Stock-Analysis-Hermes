---
type: source
title: Donchian Percent B — source card
description: 'Reference card for Donchian Percent B: definition, scale, history, availability, and interpretation.'
source_id: donchian-percent-b-da7c7e6cf4371517
corpus: technical-features
original_path: features/donchian-percent-b.md
raw_file: raw/donchian-percent-b-da7c7e6cf4371517/features/donchian-percent-b.md
content_sha256: 247b991a1521d654dc9c9781db19fc75f38b2d555f2db8a407eb2f1d2ad1ac34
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
- entities/donchian-percent-b.md
concepts:
- concepts/donchian-channel.md
sources:
- id: donchian-percent-b-da7c7e6cf4371517
  resource: ../../raw/donchian-percent-b-da7c7e6cf4371517/features/donchian-percent-b.md
  title: features/donchian-percent-b.md
---

# Donchian Percent B — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Donchian Percent B**, in the **Donchian channel** navigation family, as: (Close - lower band) / (upper band - lower band)[^donchian-percent-b-da7c7e6cf4371517]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | dimensionless ratio; may be outside 0..1[^donchian-percent-b-da7c7e6cf4371517] |
| Historical observations / parameters | 20 trading observation(s)[^donchian-percent-b-da7c7e6cf4371517] |
| Publication lag (sessions) | 0[^donchian-percent-b-da7c7e6cf4371517] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^donchian-percent-b-da7c7e6cf4371517]

## Interpretation notes

- 0 means Close is at the lower band; 1 means it is at the upper band. Values below 0 or above 1 are allowed; do not clamp them or confuse this scale with oscillator points.[^donchian-percent-b-da7c7e6cf4371517]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^donchian-percent-b-da7c7e6cf4371517]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^donchian-percent-b-da7c7e6cf4371517]

## Connections

- [Donchian Percent B](../entities/donchian-percent-b.md) — canonical feature documentation.
- [Donchian channel](../concepts/donchian-channel.md) — family interpretation and related measurements.
- [Donchian Width](donchian-width-36acbe5cb5eb4dbf.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^donchian-percent-b-da7c7e6cf4371517]
- [Donchian Oversold](donchian-oversold-8ef99972024a5eb1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^donchian-percent-b-da7c7e6cf4371517]
- [Donchian Overbought](donchian-overbought-c911c485f9d48106.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^donchian-percent-b-da7c7e6cf4371517]
- [Width Donchian Increasing](width-donchian-increasing-73b58236af259c34.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^donchian-percent-b-da7c7e6cf4371517]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^donchian-percent-b-da7c7e6cf4371517]

[^donchian-percent-b-da7c7e6cf4371517]: [Original features/donchian-percent-b.md](../../raw/donchian-percent-b-da7c7e6cf4371517/features/donchian-percent-b.md)
<!-- END GENERATED -->

## Human notes

