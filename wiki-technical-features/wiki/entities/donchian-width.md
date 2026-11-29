---
type: entity
title: Donchian Width
description: Definition, scale, history, lag, interpretation, and source-listed peers for Donchian Width.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: donchian-width-36acbe5cb5eb4dbf
  resource: ../sources/donchian-width-36acbe5cb5eb4dbf.md
  title: Donchian Width — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Donchian Width
family: Donchian channel
semantic_contract:
  meaning: (upper band - lower band) / centerline
  unit_scale: decimal ratio
  lookback_sessions: 20 trading observation(s)
  publication_lag_sessions: 0
---

# Donchian Width

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Donchian Width`. Family: [Donchian channel](../concepts/donchian-channel.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^donchian-width-36acbe5cb5eb4dbf]

(upper band - lower band) / centerline[^technical-feature-catalog-v1-1d2320657b931c88][^donchian-width-36acbe5cb5eb4dbf]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^donchian-width-36acbe5cb5eb4dbf] |
| History / parameters | 20 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^donchian-width-36acbe5cb5eb4dbf] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^donchian-width-36acbe5cb5eb4dbf] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^donchian-width-36acbe5cb5eb4dbf]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^donchian-width-36acbe5cb5eb4dbf]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^donchian-width-36acbe5cb5eb4dbf]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^donchian-width-36acbe5cb5eb4dbf]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^donchian-width-36acbe5cb5eb4dbf]

- [Width Donchian Increasing](width-donchian-increasing.md) — source-listed peer.[^donchian-width-36acbe5cb5eb4dbf]
- [Width Donchian Decreasing](width-donchian-decreasing.md) — source-listed peer.[^donchian-width-36acbe5cb5eb4dbf]
- [Donchian Oversold](donchian-oversold.md) — source-listed peer.[^donchian-width-36acbe5cb5eb4dbf]
- [Donchian Overbought](donchian-overbought.md) — source-listed peer.[^donchian-width-36acbe5cb5eb4dbf]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^donchian-width-36acbe5cb5eb4dbf]: [Donchian Width — source card](../sources/donchian-width-36acbe5cb5eb4dbf.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

