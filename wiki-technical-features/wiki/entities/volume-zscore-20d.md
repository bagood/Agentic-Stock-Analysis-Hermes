---
type: entity
title: Volume ZScore 20D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Volume ZScore 20D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
- id: volume-zscore-20d-e673609330670838
  resource: ../sources/volume-zscore-20d-e673609330670838.md
  title: Volume ZScore 20D — source card
feature_name: Volume ZScore 20D
family: Volume activity
semantic_contract:
  meaning: zscore(Volume,20)
  unit_scale: standard deviations
  lookback_sessions: 20 trading observation(s)
  publication_lag_sessions: 0
---

# Volume ZScore 20D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Volume ZScore 20D`. Family: [Volume activity](../concepts/volume-activity.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^volume-zscore-20d-e673609330670838]

zscore(Volume,20)[^technical-feature-catalog-v1-1d2320657b931c88][^volume-zscore-20d-e673609330670838]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | standard deviations[^technical-feature-catalog-v1-1d2320657b931c88][^volume-zscore-20d-e673609330670838] |
| History / parameters | 20 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^volume-zscore-20d-e673609330670838] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^volume-zscore-20d-e673609330670838] |

## Interpretation and limitations

- Interpret the value in standardized units, not percentages. zscore uses rolling population standard deviation (ddof=0); a zero denominator produces null.[^volume-zscore-20d-e673609330670838]
- Distinguish volume levels relative to history, volume changes, and return/volume relationships. Elevated activity alone does not specify price direction.[^volume-zscore-20d-e673609330670838]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^volume-zscore-20d-e673609330670838]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^volume-zscore-20d-e673609330670838]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^volume-zscore-20d-e673609330670838]

- [Volume](volume.md) — source-listed peer.[^volume-zscore-20d-e673609330670838]
- [Volume ZScore 60D](volume-zscore-60d.md) — source-listed peer.[^volume-zscore-20d-e673609330670838]
- [Up Volume Share 20D](up-volume-share-20d.md) — source-listed peer.[^volume-zscore-20d-e673609330670838]
- [Price Volume Divergence 20D](price-volume-divergence-20d.md) — source-listed peer.[^volume-zscore-20d-e673609330670838]

### Explicitly named formula inputs

- [Volume](volume.md) — named in the definition.[^volume-zscore-20d-e673609330670838]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
[^volume-zscore-20d-e673609330670838]: [Volume ZScore 20D — source card](../sources/volume-zscore-20d-e673609330670838.md)
<!-- END GENERATED -->

## Human notes

