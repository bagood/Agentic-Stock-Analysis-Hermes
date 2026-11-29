---
type: source
title: Bollinger Width — source card
description: 'Reference card for Bollinger Width: definition, scale, history, availability, and interpretation.'
source_id: bollinger-width-f29a0668e0656bda
corpus: technical-features
original_path: features/bollinger-width.md
raw_file: raw/bollinger-width-f29a0668e0656bda/features/bollinger-width.md
content_sha256: 90c7d7cfc3cf77e57a702d02890cf071c926b0d55c8215ce72ca4749d6099ecf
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
- entities/bollinger-width.md
concepts:
- concepts/bollinger-bands.md
sources:
- id: bollinger-width-f29a0668e0656bda
  resource: ../../raw/bollinger-width-f29a0668e0656bda/features/bollinger-width.md
  title: features/bollinger-width.md
---

# Bollinger Width — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Bollinger Width**, in the **Bollinger bands** navigation family, as: (upper band - lower band) / centerline[^bollinger-width-f29a0668e0656bda]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^bollinger-width-f29a0668e0656bda] |
| Historical observations / parameters | 20, standard-deviation multiplier 2[^bollinger-width-f29a0668e0656bda] |
| Publication lag (sessions) | 0[^bollinger-width-f29a0668e0656bda] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^bollinger-width-f29a0668e0656bda]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^bollinger-width-f29a0668e0656bda]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^bollinger-width-f29a0668e0656bda]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^bollinger-width-f29a0668e0656bda]

## Connections

- [Bollinger Width](../entities/bollinger-width.md) — canonical feature documentation.
- [Bollinger bands](../concepts/bollinger-bands.md) — family interpretation and related measurements.
- [Width Bollinger Increasing](width-bollinger-increasing-ad18e7ade61314be.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bollinger-width-f29a0668e0656bda]
- [Width Bollinger Decreasing](width-bollinger-decreasing-8fc63c176c5d98f9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bollinger-width-f29a0668e0656bda]
- [Bollinger Oversold](bollinger-oversold-82dc273cc79d9838.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bollinger-width-f29a0668e0656bda]
- [Bollinger Percent B](bollinger-percent-b-7d9db3ac7a663d4c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bollinger-width-f29a0668e0656bda]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^bollinger-width-f29a0668e0656bda]

[^bollinger-width-f29a0668e0656bda]: [Original features/bollinger-width.md](../../raw/bollinger-width-f29a0668e0656bda/features/bollinger-width.md)
<!-- END GENERATED -->

## Human notes

