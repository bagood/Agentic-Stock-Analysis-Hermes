---
type: entity
title: Keltner Width
description: Definition, scale, history, lag, interpretation, and source-listed peers for Keltner Width.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: keltner-width-a428a53794cb52b8
  resource: ../sources/keltner-width-a428a53794cb52b8.md
  title: Keltner Width — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Keltner Width
family: Keltner channel
semantic_contract:
  meaning: (upper band - lower band) / centerline
  unit_scale: decimal ratio
  lookback_sessions: EMA(20), ATR(10), multiplier 2; recursive history
  publication_lag_sessions: 0
---

# Keltner Width

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Keltner Width`. Family: [Keltner channel](../concepts/keltner-channel.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^keltner-width-a428a53794cb52b8]

(upper band - lower band) / centerline[^technical-feature-catalog-v1-1d2320657b931c88][^keltner-width-a428a53794cb52b8]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^keltner-width-a428a53794cb52b8] |
| History / parameters | EMA(20), ATR(10), multiplier 2; recursive history[^technical-feature-catalog-v1-1d2320657b931c88][^keltner-width-a428a53794cb52b8] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^keltner-width-a428a53794cb52b8] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^keltner-width-a428a53794cb52b8]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^keltner-width-a428a53794cb52b8]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^keltner-width-a428a53794cb52b8]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^keltner-width-a428a53794cb52b8]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^keltner-width-a428a53794cb52b8]

- [Width Keltner Increasing](width-keltner-increasing.md) — source-listed peer.[^keltner-width-a428a53794cb52b8]
- [Width Keltner Decreasing](width-keltner-decreasing.md) — source-listed peer.[^keltner-width-a428a53794cb52b8]
- [Keltner Percent B](keltner-percent-b.md) — source-listed peer.[^keltner-width-a428a53794cb52b8]
- [Keltner Overbought](keltner-overbought.md) — source-listed peer.[^keltner-width-a428a53794cb52b8]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^keltner-width-a428a53794cb52b8]: [Keltner Width — source card](../sources/keltner-width-a428a53794cb52b8.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

