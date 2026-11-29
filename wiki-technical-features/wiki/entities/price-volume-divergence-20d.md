---
type: entity
title: Price Volume Divergence 20D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Price Volume Divergence 20D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: price-volume-divergence-20d-479884a35beae7b4
  resource: ../sources/price-volume-divergence-20d-479884a35beae7b4.md
  title: Price Volume Divergence 20D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Price Volume Divergence 20D
family: Volume activity
semantic_contract:
  meaning: Log Return 5D * Volume ZScore 20D
  unit_scale: log return times standard deviations
  lookback_sessions: 20 trading observation(s)
  publication_lag_sessions: 0
---

# Price Volume Divergence 20D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Price Volume Divergence 20D`. Family: [Volume activity](../concepts/volume-activity.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^price-volume-divergence-20d-479884a35beae7b4]

Log Return 5D * Volume ZScore 20D[^technical-feature-catalog-v1-1d2320657b931c88][^price-volume-divergence-20d-479884a35beae7b4]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | log return times standard deviations[^technical-feature-catalog-v1-1d2320657b931c88][^price-volume-divergence-20d-479884a35beae7b4] |
| History / parameters | 20 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^price-volume-divergence-20d-479884a35beae7b4] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^price-volume-divergence-20d-479884a35beae7b4] |

## Interpretation and limitations

- This is a product, not a difference. A positive value can result from two positive or two negative inputs; inspect the components before describing the relationship.[^price-volume-divergence-20d-479884a35beae7b4]
- Distinguish volume levels relative to history, volume changes, and return/volume relationships. Elevated activity alone does not specify price direction.[^price-volume-divergence-20d-479884a35beae7b4]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^price-volume-divergence-20d-479884a35beae7b4]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^price-volume-divergence-20d-479884a35beae7b4]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^price-volume-divergence-20d-479884a35beae7b4]

- [Log Return 5D](log-return-5d.md) — source-listed peer.[^price-volume-divergence-20d-479884a35beae7b4]
- [Volume ZScore 20D](volume-zscore-20d.md) — source-listed peer.[^price-volume-divergence-20d-479884a35beae7b4]
- [Volume](volume.md) — source-listed peer.[^price-volume-divergence-20d-479884a35beae7b4]
- [Up Volume Share 20D](up-volume-share-20d.md) — source-listed peer.[^price-volume-divergence-20d-479884a35beae7b4]

### Explicitly named formula inputs

- [Log Return 5D](log-return-5d.md) — named in the definition.[^price-volume-divergence-20d-479884a35beae7b4]
- [Volume ZScore 20D](volume-zscore-20d.md) — named in the definition.[^price-volume-divergence-20d-479884a35beae7b4]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^price-volume-divergence-20d-479884a35beae7b4]: [Price Volume Divergence 20D — source card](../sources/price-volume-divergence-20d-479884a35beae7b4.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

