---
type: entity
title: Volume Change 1D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Volume Change 1D.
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
- id: volume-change-1d-698355a5148f6480
  resource: ../sources/volume-change-1d-698355a5148f6480.md
  title: Volume Change 1D — source card
feature_name: Volume Change 1D
family: Volume activity
semantic_contract:
  meaning: Volume(t)/Volume(t-1) - 1
  unit_scale: decimal ratio
  lookback_sessions: 1-row difference
  publication_lag_sessions: 0
---

# Volume Change 1D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Volume Change 1D`. Family: [Volume activity](../concepts/volume-activity.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^volume-change-1d-698355a5148f6480]

Volume(t)/Volume(t-1) - 1[^technical-feature-catalog-v1-1d2320657b931c88][^volume-change-1d-698355a5148f6480]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^volume-change-1d-698355a5148f6480] |
| History / parameters | 1-row difference[^technical-feature-catalog-v1-1d2320657b931c88][^volume-change-1d-698355a5148f6480] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^volume-change-1d-698355a5148f6480] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^volume-change-1d-698355a5148f6480]
- Distinguish volume levels relative to history, volume changes, and return/volume relationships. Elevated activity alone does not specify price direction.[^volume-change-1d-698355a5148f6480]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^volume-change-1d-698355a5148f6480]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^volume-change-1d-698355a5148f6480]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^volume-change-1d-698355a5148f6480]

- [Volume](volume.md) — source-listed peer.[^volume-change-1d-698355a5148f6480]
- [Volume Change 5D](volume-change-5d.md) — source-listed peer.[^volume-change-1d-698355a5148f6480]
- [Up Volume Share 20D](up-volume-share-20d.md) — source-listed peer.[^volume-change-1d-698355a5148f6480]
- [Price Volume Divergence 20D](price-volume-divergence-20d.md) — source-listed peer.[^volume-change-1d-698355a5148f6480]

### Explicitly named formula inputs

- [Volume](volume.md) — named in the definition.[^volume-change-1d-698355a5148f6480]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
[^volume-change-1d-698355a5148f6480]: [Volume Change 1D — source card](../sources/volume-change-1d-698355a5148f6480.md)
<!-- END GENERATED -->

## Human notes

