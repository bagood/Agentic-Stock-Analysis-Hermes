---
type: source
title: Width Bollinger Increasing — source card
description: 'Reference card for Width Bollinger Increasing: definition, scale, history, availability, and interpretation.'
source_id: width-bollinger-increasing-ad18e7ade61314be
corpus: technical-features
original_path: features/width-bollinger-increasing.md
raw_file: raw/width-bollinger-increasing-ad18e7ade61314be/features/width-bollinger-increasing.md
content_sha256: 2c7c8aeabbaaa1778969efb3907a273ed9bd015bab5d0ebf2d167fcd253bd4ff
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
- entities/width-bollinger-increasing.md
concepts:
- concepts/bollinger-bands.md
sources:
- id: width-bollinger-increasing-ad18e7ade61314be
  resource: ../../raw/width-bollinger-increasing-ad18e7ade61314be/features/width-bollinger-increasing.md
  title: features/width-bollinger-increasing.md
---

# Width Bollinger Increasing — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Width Bollinger Increasing**, in the **Bollinger bands** navigation family, as: 1 when normalized least-squares slope of previous 5 widths > 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^width-bollinger-increasing-ad18e7ade61314be]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^width-bollinger-increasing-ad18e7ade61314be] |
| Historical observations / parameters | 20, standard-deviation multiplier 2; plus prior 5-row slope[^width-bollinger-increasing-ad18e7ade61314be] |
| Publication lag (sessions) | 0[^width-bollinger-increasing-ad18e7ade61314be] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^width-bollinger-increasing-ad18e7ade61314be]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^width-bollinger-increasing-ad18e7ade61314be]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^width-bollinger-increasing-ad18e7ade61314be]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^width-bollinger-increasing-ad18e7ade61314be]

## Connections

- [Width Bollinger Increasing](../entities/width-bollinger-increasing.md) — canonical feature documentation.
- [Bollinger bands](../concepts/bollinger-bands.md) — family interpretation and related measurements.
- [Bollinger Width](bollinger-width-f29a0668e0656bda.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-bollinger-increasing-ad18e7ade61314be]
- [Width Bollinger Decreasing](width-bollinger-decreasing-8fc63c176c5d98f9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-bollinger-increasing-ad18e7ade61314be]
- [Bollinger Oversold](bollinger-oversold-82dc273cc79d9838.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-bollinger-increasing-ad18e7ade61314be]
- [Bollinger Percent B](bollinger-percent-b-7d9db3ac7a663d4c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^width-bollinger-increasing-ad18e7ade61314be]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^width-bollinger-increasing-ad18e7ade61314be]

[^width-bollinger-increasing-ad18e7ade61314be]: [Original features/width-bollinger-increasing.md](../../raw/width-bollinger-increasing-ad18e7ade61314be/features/width-bollinger-increasing.md)
<!-- END GENERATED -->

## Human notes

