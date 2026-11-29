---
type: source
title: Donchian Width — source card
description: 'Reference card for Donchian Width: definition, scale, history, availability, and interpretation.'
source_id: donchian-width-36acbe5cb5eb4dbf
corpus: technical-features
original_path: features/donchian-width.md
raw_file: raw/donchian-width-36acbe5cb5eb4dbf/features/donchian-width.md
content_sha256: 4ea2b3819388922d73326fc227edd154a52567b9b154cc549d960a5ed7b1e1af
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
- entities/donchian-width.md
concepts:
- concepts/donchian-channel.md
sources:
- id: donchian-width-36acbe5cb5eb4dbf
  resource: ../../raw/donchian-width-36acbe5cb5eb4dbf/features/donchian-width.md
  title: features/donchian-width.md
---

# Donchian Width — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Donchian Width**, in the **Donchian channel** navigation family, as: (upper band - lower band) / centerline[^donchian-width-36acbe5cb5eb4dbf]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^donchian-width-36acbe5cb5eb4dbf] |
| Historical observations / parameters | 20 trading observation(s)[^donchian-width-36acbe5cb5eb4dbf] |
| Publication lag (sessions) | 0[^donchian-width-36acbe5cb5eb4dbf] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^donchian-width-36acbe5cb5eb4dbf]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^donchian-width-36acbe5cb5eb4dbf]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^donchian-width-36acbe5cb5eb4dbf]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^donchian-width-36acbe5cb5eb4dbf]

## Connections

- [Donchian Width](../entities/donchian-width.md) — canonical feature documentation.
- [Donchian channel](../concepts/donchian-channel.md) — family interpretation and related measurements.
- [Width Donchian Increasing](width-donchian-increasing-73b58236af259c34.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^donchian-width-36acbe5cb5eb4dbf]
- [Width Donchian Decreasing](width-donchian-decreasing-24bca532102dbe21.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^donchian-width-36acbe5cb5eb4dbf]
- [Donchian Oversold](donchian-oversold-8ef99972024a5eb1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^donchian-width-36acbe5cb5eb4dbf]
- [Donchian Overbought](donchian-overbought-c911c485f9d48106.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^donchian-width-36acbe5cb5eb4dbf]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^donchian-width-36acbe5cb5eb4dbf]

[^donchian-width-36acbe5cb5eb4dbf]: [Original features/donchian-width.md](../../raw/donchian-width-36acbe5cb5eb4dbf/features/donchian-width.md)
<!-- END GENERATED -->

## Human notes

