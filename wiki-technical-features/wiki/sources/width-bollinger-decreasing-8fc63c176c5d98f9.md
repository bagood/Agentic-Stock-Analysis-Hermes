---
type: source
title: Width Bollinger Decreasing — source card
description: 'Reference card for Width Bollinger Decreasing: definition, scale, history, availability, and interpretation.'
source_id: width-bollinger-decreasing-8fc63c176c5d98f9
corpus: technical-features
original_path: features/width-bollinger-decreasing.md
raw_file: raw/width-bollinger-decreasing-8fc63c176c5d98f9/features/width-bollinger-decreasing.md
content_sha256: d4128438907699b9ad43e22ea56ba95d7f7a95bdeb5eb59be1f0154c82f7e9d2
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
- entities/width-bollinger-decreasing.md
concepts:
- concepts/bollinger-bands.md
sources:
- id: width-bollinger-decreasing-8fc63c176c5d98f9
  resource: ../../raw/width-bollinger-decreasing-8fc63c176c5d98f9/features/width-bollinger-decreasing.md
  title: features/width-bollinger-decreasing.md
---

# Width Bollinger Decreasing — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Width Bollinger Decreasing**, in the **Bollinger bands** navigation family, as: 1 when normalized least-squares slope of previous 5 widths < 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^width-bollinger-decreasing-8fc63c176c5d98f9]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^width-bollinger-decreasing-8fc63c176c5d98f9] |
| Historical observations / parameters | 20, standard-deviation multiplier 2; plus prior 5-row slope[^width-bollinger-decreasing-8fc63c176c5d98f9] |
| Publication lag (sessions) | 0[^width-bollinger-decreasing-8fc63c176c5d98f9] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^width-bollinger-decreasing-8fc63c176c5d98f9]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^width-bollinger-decreasing-8fc63c176c5d98f9]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^width-bollinger-decreasing-8fc63c176c5d98f9]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^width-bollinger-decreasing-8fc63c176c5d98f9]

## Connections

- [Width Bollinger Decreasing](../entities/width-bollinger-decreasing.md) — canonical feature documentation.
- [Bollinger bands](../concepts/bollinger-bands.md) — family interpretation and related measurements.
- [Bollinger Width](bollinger-width-f29a0668e0656bda.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-bollinger-decreasing-8fc63c176c5d98f9]
- [Width Bollinger Increasing](width-bollinger-increasing-ad18e7ade61314be.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-bollinger-decreasing-8fc63c176c5d98f9]
- [Bollinger Oversold](bollinger-oversold-82dc273cc79d9838.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-bollinger-decreasing-8fc63c176c5d98f9]
- [Bollinger Percent B](bollinger-percent-b-7d9db3ac7a663d4c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-bollinger-decreasing-8fc63c176c5d98f9]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^width-bollinger-decreasing-8fc63c176c5d98f9]

[^width-bollinger-decreasing-8fc63c176c5d98f9]: [Original features/width-bollinger-decreasing.md](../../raw/width-bollinger-decreasing-8fc63c176c5d98f9/features/width-bollinger-decreasing.md)
<!-- END GENERATED -->

## Human notes

