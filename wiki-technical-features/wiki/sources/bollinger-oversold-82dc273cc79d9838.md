---
type: source
title: Bollinger Oversold — source card
description: 'Reference card for Bollinger Oversold: definition, scale, history, availability, and interpretation.'
source_id: bollinger-oversold-82dc273cc79d9838
corpus: technical-features
original_path: features/bollinger-oversold.md
raw_file: raw/bollinger-oversold-82dc273cc79d9838/features/bollinger-oversold.md
content_sha256: 7e3a666649d69655444279e9982dfb0aee4b96fb50543f616276b4881ca4ea2f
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
- entities/bollinger-oversold.md
concepts:
- concepts/bollinger-bands.md
sources:
- id: bollinger-oversold-82dc273cc79d9838
  resource: ../../raw/bollinger-oversold-82dc273cc79d9838/features/bollinger-oversold.md
  title: features/bollinger-oversold.md
---

# Bollinger Oversold — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Bollinger Oversold**, in the **Bollinger bands** navigation family, as: 1 when Close <= lower band; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^bollinger-oversold-82dc273cc79d9838]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^bollinger-oversold-82dc273cc79d9838] |
| Historical observations / parameters | 20, standard-deviation multiplier 2[^bollinger-oversold-82dc273cc79d9838] |
| Publication lag (sessions) | 0[^bollinger-oversold-82dc273cc79d9838] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^bollinger-oversold-82dc273cc79d9838]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^bollinger-oversold-82dc273cc79d9838]
- The label records the stated threshold or band condition. It does not guarantee a reversal or supply a trade instruction.[^bollinger-oversold-82dc273cc79d9838]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^bollinger-oversold-82dc273cc79d9838]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^bollinger-oversold-82dc273cc79d9838]

## Connections

- [Bollinger Oversold](../entities/bollinger-oversold.md) — canonical feature documentation.
- [Bollinger bands](../concepts/bollinger-bands.md) — family interpretation and related measurements.
- [Bollinger Percent B](bollinger-percent-b-7d9db3ac7a663d4c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bollinger-oversold-82dc273cc79d9838]
- [Bollinger Width](bollinger-width-f29a0668e0656bda.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bollinger-oversold-82dc273cc79d9838]
- [Width Bollinger Increasing](width-bollinger-increasing-ad18e7ade61314be.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bollinger-oversold-82dc273cc79d9838]
- [Bollinger Overbought](bollinger-overbought-8d21520564770d73.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bollinger-oversold-82dc273cc79d9838]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^bollinger-oversold-82dc273cc79d9838]

[^bollinger-oversold-82dc273cc79d9838]: [Original features/bollinger-oversold.md](../../raw/bollinger-oversold-82dc273cc79d9838/features/bollinger-oversold.md)
<!-- END GENERATED -->

## Human notes

