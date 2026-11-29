---
type: entity
title: Return Volume Correlation 60D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Return Volume Correlation 60D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: return-volume-correlation-60d-901b1cfd2fd2789b
  resource: ../sources/return-volume-correlation-60d-901b1cfd2fd2789b.md
  title: Return Volume Correlation 60D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Return Volume Correlation 60D
family: Volume activity
semantic_contract:
  meaning: corr(log return 1D, Volume change 1D,60)
  unit_scale: correlation -1..1
  lookback_sessions: 60 plus prior observation
  publication_lag_sessions: 0
---

# Return Volume Correlation 60D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Return Volume Correlation 60D`. Family: [Volume activity](../concepts/volume-activity.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^return-volume-correlation-60d-901b1cfd2fd2789b]

corr(log return 1D, Volume change 1D,60)[^technical-feature-catalog-v1-1d2320657b931c88][^return-volume-correlation-60d-901b1cfd2fd2789b]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | correlation -1..1[^technical-feature-catalog-v1-1d2320657b931c88][^return-volume-correlation-60d-901b1cfd2fd2789b] |
| History / parameters | 60 plus prior observation[^technical-feature-catalog-v1-1d2320657b931c88][^return-volume-correlation-60d-901b1cfd2fd2789b] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^return-volume-correlation-60d-901b1cfd2fd2789b] |

## Interpretation and limitations

- Positive and negative values describe the sign of the historical association; zero describes no linear association in that window. Correlation does not establish causation or forecast direction.[^return-volume-correlation-60d-901b1cfd2fd2789b]
- Distinguish volume levels relative to history, volume changes, and return/volume relationships. Elevated activity alone does not specify price direction.[^return-volume-correlation-60d-901b1cfd2fd2789b]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^return-volume-correlation-60d-901b1cfd2fd2789b]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^return-volume-correlation-60d-901b1cfd2fd2789b]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^return-volume-correlation-60d-901b1cfd2fd2789b]

- [Log Return 1D](log-return-1d.md) — source-listed peer.[^return-volume-correlation-60d-901b1cfd2fd2789b]
- [Volume Change 1D](volume-change-1d.md) — source-listed peer.[^return-volume-correlation-60d-901b1cfd2fd2789b]
- [Volume ZScore 60D](volume-zscore-60d.md) — source-listed peer.[^return-volume-correlation-60d-901b1cfd2fd2789b]
- [Volume](volume.md) — source-listed peer.[^return-volume-correlation-60d-901b1cfd2fd2789b]

### Explicitly named formula inputs

- [Volume](volume.md) — named in the definition.[^return-volume-correlation-60d-901b1cfd2fd2789b]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^return-volume-correlation-60d-901b1cfd2fd2789b]: [Return Volume Correlation 60D — source card](../sources/return-volume-correlation-60d-901b1cfd2fd2789b.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

