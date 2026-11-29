---
type: entity
title: Dollar Volume Ratio 20D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Dollar Volume Ratio 20D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: dollar-volume-ratio-20d-7d0cc0bf704800f4
  resource: ../sources/dollar-volume-ratio-20d-7d0cc0bf704800f4.md
  title: Dollar Volume Ratio 20D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Dollar Volume Ratio 20D
family: Volume activity
semantic_contract:
  meaning: Close*Volume / mean(Close*Volume,20); local IDR traded-value proxy despite name
  unit_scale: dimensionless ratio
  lookback_sessions: 20 trading observation(s)
  publication_lag_sessions: 0
---

# Dollar Volume Ratio 20D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Dollar Volume Ratio 20D`. Family: [Volume activity](../concepts/volume-activity.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^dollar-volume-ratio-20d-7d0cc0bf704800f4]

Close*Volume / mean(Close*Volume,20); local IDR traded-value proxy despite name[^technical-feature-catalog-v1-1d2320657b931c88][^dollar-volume-ratio-20d-7d0cc0bf704800f4]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | dimensionless ratio[^technical-feature-catalog-v1-1d2320657b931c88][^dollar-volume-ratio-20d-7d0cc0bf704800f4] |
| History / parameters | 20 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^dollar-volume-ratio-20d-7d0cc0bf704800f4] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^dollar-volume-ratio-20d-7d0cc0bf704800f4] |

## Interpretation and limitations

- Interpret the ratio using its stated numerator and denominator. A value of 1 is equality of those quantities, not automatically a neutral market signal.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]
- Despite its name, the numerator is a local IDR traded-value proxy. Do not treat it as USD volume or apply currency conversion from the name.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]
- Distinguish volume levels relative to history, volume changes, and return/volume relationships. Elevated activity alone does not specify price direction.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]

- [Volume](volume.md) — source-listed peer.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]
- [Volume Ratio 20D](volume-ratio-20d.md) — source-listed peer.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]
- [Up Volume Share 20D](up-volume-share-20d.md) — source-listed peer.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]
- [Price Volume Divergence 20D](price-volume-divergence-20d.md) — source-listed peer.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]

### Explicitly named formula inputs

- [Close](close.md) — named in the definition.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]
- [Volume](volume.md) — named in the definition.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^dollar-volume-ratio-20d-7d0cc0bf704800f4]: [Dollar Volume Ratio 20D — source card](../sources/dollar-volume-ratio-20d-7d0cc0bf704800f4.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

