---
type: source
title: Bollinger Overbought — source card
description: 'Reference card for Bollinger Overbought: definition, scale, history, availability, and interpretation.'
source_id: bollinger-overbought-8d21520564770d73
corpus: technical-features
original_path: features/bollinger-overbought.md
raw_file: raw/bollinger-overbought-8d21520564770d73/features/bollinger-overbought.md
content_sha256: b5caa6b5b84ffc99c653081a90cd0c88205ac0886108fe8dca6aee3bc129c8b8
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
- entities/bollinger-overbought.md
concepts:
- concepts/bollinger-bands.md
sources:
- id: bollinger-overbought-8d21520564770d73
  resource: ../../raw/bollinger-overbought-8d21520564770d73/features/bollinger-overbought.md
  title: features/bollinger-overbought.md
---

# Bollinger Overbought — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Bollinger Overbought**, in the **Bollinger bands** navigation family, as: 1 when Close >= upper band; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^bollinger-overbought-8d21520564770d73]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^bollinger-overbought-8d21520564770d73] |
| Historical observations / parameters | 20, standard-deviation multiplier 2[^bollinger-overbought-8d21520564770d73] |
| Publication lag (sessions) | 0[^bollinger-overbought-8d21520564770d73] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^bollinger-overbought-8d21520564770d73]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^bollinger-overbought-8d21520564770d73]
- The label records the stated threshold or band condition. It does not guarantee a reversal or supply a trade instruction.[^bollinger-overbought-8d21520564770d73]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^bollinger-overbought-8d21520564770d73]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^bollinger-overbought-8d21520564770d73]

## Connections

- [Bollinger Overbought](../entities/bollinger-overbought.md) — canonical feature documentation.
- [Bollinger bands](../concepts/bollinger-bands.md) — family interpretation and related measurements.
- [Bollinger Oversold](bollinger-oversold-82dc273cc79d9838.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bollinger-overbought-8d21520564770d73]
- [Bollinger Percent B](bollinger-percent-b-7d9db3ac7a663d4c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bollinger-overbought-8d21520564770d73]
- [Bollinger Width](bollinger-width-f29a0668e0656bda.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bollinger-overbought-8d21520564770d73]
- [Width Bollinger Increasing](width-bollinger-increasing-ad18e7ade61314be.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^bollinger-overbought-8d21520564770d73]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^bollinger-overbought-8d21520564770d73]

[^bollinger-overbought-8d21520564770d73]: [Original features/bollinger-overbought.md](../../raw/bollinger-overbought-8d21520564770d73/features/bollinger-overbought.md)
<!-- END GENERATED -->

## Human notes

