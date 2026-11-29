---
type: entity
title: Up Volume Share 20D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Up Volume Share 20D.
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
- id: up-volume-share-20d-fc89bd6456b20391
  resource: ../sources/up-volume-share-20d-fc89bd6456b20391.md
  title: Up Volume Share 20D — source card
feature_name: Up Volume Share 20D
family: Volume activity
semantic_contract:
  meaning: sum(Volume where Close > previous Close,20) / sum(Volume,20)
  unit_scale: fraction 0..1
  lookback_sessions: 20 plus prior close
  publication_lag_sessions: 0
---

# Up Volume Share 20D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Up Volume Share 20D`. Family: [Volume activity](../concepts/volume-activity.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^up-volume-share-20d-fc89bd6456b20391]

sum(Volume where Close > previous Close,20) / sum(Volume,20)[^technical-feature-catalog-v1-1d2320657b931c88][^up-volume-share-20d-fc89bd6456b20391]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | fraction 0..1[^technical-feature-catalog-v1-1d2320657b931c88][^up-volume-share-20d-fc89bd6456b20391] |
| History / parameters | 20 plus prior close[^technical-feature-catalog-v1-1d2320657b931c88][^up-volume-share-20d-fc89bd6456b20391] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^up-volume-share-20d-fc89bd6456b20391] |

## Interpretation and limitations

- Read 0.60 as a 60% share. Keep the definition’s basis: a share of days and a share of volume are different measures.[^up-volume-share-20d-fc89bd6456b20391]
- Distinguish volume levels relative to history, volume changes, and return/volume relationships. Elevated activity alone does not specify price direction.[^up-volume-share-20d-fc89bd6456b20391]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^up-volume-share-20d-fc89bd6456b20391]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^up-volume-share-20d-fc89bd6456b20391]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^up-volume-share-20d-fc89bd6456b20391]

- [Volume](volume.md) — source-listed peer.[^up-volume-share-20d-fc89bd6456b20391]
- [Price Volume Divergence 20D](price-volume-divergence-20d.md) — source-listed peer.[^up-volume-share-20d-fc89bd6456b20391]
- [Dollar Volume Ratio 20D](dollar-volume-ratio-20d.md) — source-listed peer.[^up-volume-share-20d-fc89bd6456b20391]
- [Return Volume Correlation 20D](return-volume-correlation-20d.md) — source-listed peer.[^up-volume-share-20d-fc89bd6456b20391]

### Explicitly named formula inputs

- [Volume](volume.md) — named in the definition.[^up-volume-share-20d-fc89bd6456b20391]
- [Close](close.md) — named in the definition.[^up-volume-share-20d-fc89bd6456b20391]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
[^up-volume-share-20d-fc89bd6456b20391]: [Up Volume Share 20D — source card](../sources/up-volume-share-20d-fc89bd6456b20391.md)
<!-- END GENERATED -->

## Human notes

