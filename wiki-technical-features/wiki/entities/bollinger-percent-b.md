---
type: entity
title: Bollinger Percent B
description: Definition, scale, history, lag, interpretation, and source-listed peers for Bollinger Percent B.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: bollinger-percent-b-7d9db3ac7a663d4c
  resource: ../sources/bollinger-percent-b-7d9db3ac7a663d4c.md
  title: Bollinger Percent B — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Bollinger Percent B
family: Bollinger bands
semantic_contract:
  meaning: (Close - lower band) / (upper band - lower band)
  unit_scale: dimensionless ratio; may be outside 0..1
  lookback_sessions: 20, standard-deviation multiplier 2
  publication_lag_sessions: 0
---

# Bollinger Percent B

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Bollinger Percent B`. Family: [Bollinger bands](../concepts/bollinger-bands.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^bollinger-percent-b-7d9db3ac7a663d4c]

(Close - lower band) / (upper band - lower band)[^technical-feature-catalog-v1-1d2320657b931c88][^bollinger-percent-b-7d9db3ac7a663d4c]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | dimensionless ratio; may be outside 0..1[^technical-feature-catalog-v1-1d2320657b931c88][^bollinger-percent-b-7d9db3ac7a663d4c] |
| History / parameters | 20, standard-deviation multiplier 2[^technical-feature-catalog-v1-1d2320657b931c88][^bollinger-percent-b-7d9db3ac7a663d4c] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^bollinger-percent-b-7d9db3ac7a663d4c] |

## Interpretation and limitations

- 0 means Close is at the lower band; 1 means it is at the upper band. Values below 0 or above 1 are allowed; do not clamp them or confuse this scale with oscillator points.[^bollinger-percent-b-7d9db3ac7a663d4c]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^bollinger-percent-b-7d9db3ac7a663d4c]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^bollinger-percent-b-7d9db3ac7a663d4c]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^bollinger-percent-b-7d9db3ac7a663d4c]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^bollinger-percent-b-7d9db3ac7a663d4c]

- [Bollinger Oversold](bollinger-oversold.md) — source-listed peer.[^bollinger-percent-b-7d9db3ac7a663d4c]
- [Bollinger Width](bollinger-width.md) — source-listed peer.[^bollinger-percent-b-7d9db3ac7a663d4c]
- [Width Bollinger Increasing](width-bollinger-increasing.md) — source-listed peer.[^bollinger-percent-b-7d9db3ac7a663d4c]
- [Bollinger Overbought](bollinger-overbought.md) — source-listed peer.[^bollinger-percent-b-7d9db3ac7a663d4c]

### Explicitly named formula inputs

- [Close](close.md) — named in the definition.[^bollinger-percent-b-7d9db3ac7a663d4c]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^bollinger-percent-b-7d9db3ac7a663d4c]: [Bollinger Percent B — source card](../sources/bollinger-percent-b-7d9db3ac7a663d4c.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

