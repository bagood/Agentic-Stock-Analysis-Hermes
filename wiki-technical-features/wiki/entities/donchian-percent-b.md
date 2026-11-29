---
type: entity
title: Donchian Percent B
description: Definition, scale, history, lag, interpretation, and source-listed peers for Donchian Percent B.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: donchian-percent-b-da7c7e6cf4371517
  resource: ../sources/donchian-percent-b-da7c7e6cf4371517.md
  title: Donchian Percent B — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Donchian Percent B
family: Donchian channel
semantic_contract:
  meaning: (Close - lower band) / (upper band - lower band)
  unit_scale: dimensionless ratio; may be outside 0..1
  lookback_sessions: 20 trading observation(s)
  publication_lag_sessions: 0
---

# Donchian Percent B

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Donchian Percent B`. Family: [Donchian channel](../concepts/donchian-channel.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^donchian-percent-b-da7c7e6cf4371517]

(Close - lower band) / (upper band - lower band)[^technical-feature-catalog-v1-1d2320657b931c88][^donchian-percent-b-da7c7e6cf4371517]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | dimensionless ratio; may be outside 0..1[^technical-feature-catalog-v1-1d2320657b931c88][^donchian-percent-b-da7c7e6cf4371517] |
| History / parameters | 20 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^donchian-percent-b-da7c7e6cf4371517] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^donchian-percent-b-da7c7e6cf4371517] |

## Interpretation and limitations

- 0 means Close is at the lower band; 1 means it is at the upper band. Values below 0 or above 1 are allowed; do not clamp them or confuse this scale with oscillator points.[^donchian-percent-b-da7c7e6cf4371517]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^donchian-percent-b-da7c7e6cf4371517]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^donchian-percent-b-da7c7e6cf4371517]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^donchian-percent-b-da7c7e6cf4371517]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^donchian-percent-b-da7c7e6cf4371517]

- [Donchian Width](donchian-width.md) — source-listed peer.[^donchian-percent-b-da7c7e6cf4371517]
- [Donchian Oversold](donchian-oversold.md) — source-listed peer.[^donchian-percent-b-da7c7e6cf4371517]
- [Donchian Overbought](donchian-overbought.md) — source-listed peer.[^donchian-percent-b-da7c7e6cf4371517]
- [Width Donchian Increasing](width-donchian-increasing.md) — source-listed peer.[^donchian-percent-b-da7c7e6cf4371517]

### Explicitly named formula inputs

- [Close](close.md) — named in the definition.[^donchian-percent-b-da7c7e6cf4371517]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^donchian-percent-b-da7c7e6cf4371517]: [Donchian Percent B — source card](../sources/donchian-percent-b-da7c7e6cf4371517.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

