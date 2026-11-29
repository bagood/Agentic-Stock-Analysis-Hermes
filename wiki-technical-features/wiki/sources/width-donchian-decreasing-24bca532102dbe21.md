---
type: source
title: Width Donchian Decreasing — source card
description: 'Reference card for Width Donchian Decreasing: definition, scale, history, availability, and interpretation.'
source_id: width-donchian-decreasing-24bca532102dbe21
corpus: technical-features
original_path: features/width-donchian-decreasing.md
raw_file: raw/width-donchian-decreasing-24bca532102dbe21/features/width-donchian-decreasing.md
content_sha256: c351f45784a41e9d89cbc605161c822bc1d08726ba3755e112edcd987984ca87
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
- entities/width-donchian-decreasing.md
concepts:
- concepts/donchian-channel.md
sources:
- id: width-donchian-decreasing-24bca532102dbe21
  resource: ../../raw/width-donchian-decreasing-24bca532102dbe21/features/width-donchian-decreasing.md
  title: features/width-donchian-decreasing.md
---

# Width Donchian Decreasing — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Width Donchian Decreasing**, in the **Donchian channel** navigation family, as: 1 when normalized least-squares slope of previous 5 widths < 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^width-donchian-decreasing-24bca532102dbe21]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^width-donchian-decreasing-24bca532102dbe21] |
| Historical observations / parameters | 20; plus prior 5-row slope[^width-donchian-decreasing-24bca532102dbe21] |
| Publication lag (sessions) | 0[^width-donchian-decreasing-24bca532102dbe21] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^width-donchian-decreasing-24bca532102dbe21]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^width-donchian-decreasing-24bca532102dbe21]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^width-donchian-decreasing-24bca532102dbe21]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^width-donchian-decreasing-24bca532102dbe21]

## Connections

- [Width Donchian Decreasing](../entities/width-donchian-decreasing.md) — canonical feature documentation.
- [Donchian channel](../concepts/donchian-channel.md) — family interpretation and related measurements.
- [Donchian Width](donchian-width-36acbe5cb5eb4dbf.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-donchian-decreasing-24bca532102dbe21]
- [Width Donchian Increasing](width-donchian-increasing-73b58236af259c34.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-donchian-decreasing-24bca532102dbe21]
- [Donchian Oversold](donchian-oversold-8ef99972024a5eb1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-donchian-decreasing-24bca532102dbe21]
- [Donchian Overbought](donchian-overbought-c911c485f9d48106.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-donchian-decreasing-24bca532102dbe21]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^width-donchian-decreasing-24bca532102dbe21]

[^width-donchian-decreasing-24bca532102dbe21]: [Original features/width-donchian-decreasing.md](../../raw/width-donchian-decreasing-24bca532102dbe21/features/width-donchian-decreasing.md)
<!-- END GENERATED -->

## Human notes

