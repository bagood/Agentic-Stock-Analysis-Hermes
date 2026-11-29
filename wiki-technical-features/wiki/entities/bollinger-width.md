---
type: entity
title: Bollinger Width
description: Definition, scale, history, lag, interpretation, and source-listed peers for Bollinger Width.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: bollinger-width-f29a0668e0656bda
  resource: ../sources/bollinger-width-f29a0668e0656bda.md
  title: Bollinger Width — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Bollinger Width
family: Bollinger bands
semantic_contract:
  meaning: (upper band - lower band) / centerline
  unit_scale: decimal ratio
  lookback_sessions: 20, standard-deviation multiplier 2
  publication_lag_sessions: 0
---

# Bollinger Width

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Bollinger Width`. Family: [Bollinger bands](../concepts/bollinger-bands.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^bollinger-width-f29a0668e0656bda]

(upper band - lower band) / centerline[^technical-feature-catalog-v1-1d2320657b931c88][^bollinger-width-f29a0668e0656bda]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^bollinger-width-f29a0668e0656bda] |
| History / parameters | 20, standard-deviation multiplier 2[^technical-feature-catalog-v1-1d2320657b931c88][^bollinger-width-f29a0668e0656bda] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^bollinger-width-f29a0668e0656bda] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^bollinger-width-f29a0668e0656bda]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^bollinger-width-f29a0668e0656bda]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^bollinger-width-f29a0668e0656bda]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^bollinger-width-f29a0668e0656bda]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^bollinger-width-f29a0668e0656bda]

- [Width Bollinger Increasing](width-bollinger-increasing.md) — source-listed peer.[^bollinger-width-f29a0668e0656bda]
- [Width Bollinger Decreasing](width-bollinger-decreasing.md) — source-listed peer.[^bollinger-width-f29a0668e0656bda]
- [Bollinger Oversold](bollinger-oversold.md) — source-listed peer.[^bollinger-width-f29a0668e0656bda]
- [Bollinger Percent B](bollinger-percent-b.md) — source-listed peer.[^bollinger-width-f29a0668e0656bda]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^bollinger-width-f29a0668e0656bda]: [Bollinger Width — source card](../sources/bollinger-width-f29a0668e0656bda.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

