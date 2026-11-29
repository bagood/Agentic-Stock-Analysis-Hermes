---
type: entity
title: Bollinger Oversold
description: Definition, scale, history, lag, interpretation, and source-listed peers for Bollinger Oversold.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: bollinger-oversold-82dc273cc79d9838
  resource: ../sources/bollinger-oversold-82dc273cc79d9838.md
  title: Bollinger Oversold — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Bollinger Oversold
family: Bollinger bands
semantic_contract:
  meaning: 1 when Close <= lower band; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: 20, standard-deviation multiplier 2
  publication_lag_sessions: 0
---

# Bollinger Oversold

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Bollinger Oversold`. Family: [Bollinger bands](../concepts/bollinger-bands.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^bollinger-oversold-82dc273cc79d9838]

1 when Close <= lower band; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^bollinger-oversold-82dc273cc79d9838]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^bollinger-oversold-82dc273cc79d9838] |
| History / parameters | 20, standard-deviation multiplier 2[^technical-feature-catalog-v1-1d2320657b931c88][^bollinger-oversold-82dc273cc79d9838] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^bollinger-oversold-82dc273cc79d9838] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^bollinger-oversold-82dc273cc79d9838]
- The label records the stated threshold or band condition. It does not guarantee a reversal or supply a trade instruction.[^bollinger-oversold-82dc273cc79d9838]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^bollinger-oversold-82dc273cc79d9838]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^bollinger-oversold-82dc273cc79d9838]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^bollinger-oversold-82dc273cc79d9838]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^bollinger-oversold-82dc273cc79d9838]

- [Bollinger Percent B](bollinger-percent-b.md) — source-listed peer.[^bollinger-oversold-82dc273cc79d9838]
- [Bollinger Width](bollinger-width.md) — source-listed peer.[^bollinger-oversold-82dc273cc79d9838]
- [Width Bollinger Increasing](width-bollinger-increasing.md) — source-listed peer.[^bollinger-oversold-82dc273cc79d9838]
- [Bollinger Overbought](bollinger-overbought.md) — source-listed peer.[^bollinger-oversold-82dc273cc79d9838]

### Explicitly named formula inputs

- [Close](close.md) — named in the definition.[^bollinger-oversold-82dc273cc79d9838]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^bollinger-oversold-82dc273cc79d9838]: [Bollinger Oversold — source card](../sources/bollinger-oversold-82dc273cc79d9838.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

