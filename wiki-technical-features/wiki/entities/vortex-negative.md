---
type: entity
title: Vortex Negative
description: Definition, scale, history, lag, interpretation, and source-listed peers for Vortex Negative.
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
- id: vortex-negative-4ef3c1aeddbd5a85
  resource: ../sources/vortex-negative-4ef3c1aeddbd5a85.md
  title: Vortex Negative — source card
feature_name: Vortex Negative
family: Vortex
semantic_contract:
  meaning: Negative Vortex movement / summed true range
  unit_scale: dimensionless ratio
  lookback_sessions: 14 trading observation(s)
  publication_lag_sessions: 0
---

# Vortex Negative

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Vortex Negative`. Family: [Vortex](../concepts/vortex.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-negative-4ef3c1aeddbd5a85]

Negative Vortex movement / summed true range[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-negative-4ef3c1aeddbd5a85]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | dimensionless ratio[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-negative-4ef3c1aeddbd5a85] |
| History / parameters | 14 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-negative-4ef3c1aeddbd5a85] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-negative-4ef3c1aeddbd5a85] |

## Interpretation and limitations

- Interpret the ratio using its stated numerator and denominator. A value of 1 is equality of those quantities, not automatically a neutral market signal.[^vortex-negative-4ef3c1aeddbd5a85]
- Use Positive and Negative together; the spread states their difference. A direction flag gives the comparison result without its magnitude.[^vortex-negative-4ef3c1aeddbd5a85]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^vortex-negative-4ef3c1aeddbd5a85]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^vortex-negative-4ef3c1aeddbd5a85]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^vortex-negative-4ef3c1aeddbd5a85]

- [Vortex Positive](vortex-positive.md) — source-listed peer.[^vortex-negative-4ef3c1aeddbd5a85]
- [Vortex Positive Direction](vortex-positive-direction.md) — source-listed peer.[^vortex-negative-4ef3c1aeddbd5a85]
- [Vortex Spread](vortex-spread.md) — source-listed peer.[^vortex-negative-4ef3c1aeddbd5a85]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
[^vortex-negative-4ef3c1aeddbd5a85]: [Vortex Negative — source card](../sources/vortex-negative-4ef3c1aeddbd5a85.md)
<!-- END GENERATED -->

## Human notes

