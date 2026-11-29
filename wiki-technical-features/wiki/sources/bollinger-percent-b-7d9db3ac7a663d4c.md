---
type: source
title: Bollinger Percent B — source card
description: 'Reference card for Bollinger Percent B: definition, scale, history, availability, and interpretation.'
source_id: bollinger-percent-b-7d9db3ac7a663d4c
corpus: technical-features
original_path: features/bollinger-percent-b.md
raw_file: raw/bollinger-percent-b-7d9db3ac7a663d4c/features/bollinger-percent-b.md
content_sha256: ebb2827d263e124699a4031f3aef29aa4ef0c614471efc742b9dd085984f59a6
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
- entities/bollinger-percent-b.md
concepts:
- concepts/bollinger-bands.md
sources:
- id: bollinger-percent-b-7d9db3ac7a663d4c
  resource: ../../raw/bollinger-percent-b-7d9db3ac7a663d4c/features/bollinger-percent-b.md
  title: features/bollinger-percent-b.md
---

# Bollinger Percent B — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Bollinger Percent B**, in the **Bollinger bands** navigation family, as: (Close - lower band) / (upper band - lower band)[^bollinger-percent-b-7d9db3ac7a663d4c]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | dimensionless ratio; may be outside 0..1[^bollinger-percent-b-7d9db3ac7a663d4c] |
| Historical observations / parameters | 20, standard-deviation multiplier 2[^bollinger-percent-b-7d9db3ac7a663d4c] |
| Publication lag (sessions) | 0[^bollinger-percent-b-7d9db3ac7a663d4c] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^bollinger-percent-b-7d9db3ac7a663d4c]

## Interpretation notes

- 0 means Close is at the lower band; 1 means it is at the upper band. Values below 0 or above 1 are allowed; do not clamp them or confuse this scale with oscillator points.[^bollinger-percent-b-7d9db3ac7a663d4c]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^bollinger-percent-b-7d9db3ac7a663d4c]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^bollinger-percent-b-7d9db3ac7a663d4c]

## Connections

- [Bollinger Percent B](../entities/bollinger-percent-b.md) — canonical feature documentation.
- [Bollinger bands](../concepts/bollinger-bands.md) — family interpretation and related measurements.
- [Bollinger Oversold](bollinger-oversold-82dc273cc79d9838.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bollinger-percent-b-7d9db3ac7a663d4c]
- [Bollinger Width](bollinger-width-f29a0668e0656bda.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bollinger-percent-b-7d9db3ac7a663d4c]
- [Width Bollinger Increasing](width-bollinger-increasing-ad18e7ade61314be.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bollinger-percent-b-7d9db3ac7a663d4c]
- [Bollinger Overbought](bollinger-overbought-8d21520564770d73.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bollinger-percent-b-7d9db3ac7a663d4c]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^bollinger-percent-b-7d9db3ac7a663d4c]

[^bollinger-percent-b-7d9db3ac7a663d4c]: [Original features/bollinger-percent-b.md](../../raw/bollinger-percent-b-7d9db3ac7a663d4c/features/bollinger-percent-b.md)
<!-- END GENERATED -->

## Human notes

