---
type: entity
title: Vortex Positive
description: Definition, scale, history, lag, interpretation, and source-listed peers for Vortex Positive.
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
- id: vortex-positive-01bfca5c30b71844
  resource: ../sources/vortex-positive-01bfca5c30b71844.md
  title: Vortex Positive — source card
feature_name: Vortex Positive
family: Vortex
semantic_contract:
  meaning: Positive Vortex movement / summed true range
  unit_scale: dimensionless ratio
  lookback_sessions: 14 trading observation(s)
  publication_lag_sessions: 0
---

# Vortex Positive

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Vortex Positive`. Family: [Vortex](../concepts/vortex.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-positive-01bfca5c30b71844]

Positive Vortex movement / summed true range[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-positive-01bfca5c30b71844]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | dimensionless ratio[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-positive-01bfca5c30b71844] |
| History / parameters | 14 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-positive-01bfca5c30b71844] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-positive-01bfca5c30b71844] |

## Interpretation and limitations

- Interpret the ratio using its stated numerator and denominator. A value of 1 is equality of those quantities, not automatically a neutral market signal.[^vortex-positive-01bfca5c30b71844]
- Use Positive and Negative together; the spread states their difference. A direction flag gives the comparison result without its magnitude.[^vortex-positive-01bfca5c30b71844]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^vortex-positive-01bfca5c30b71844]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^vortex-positive-01bfca5c30b71844]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^vortex-positive-01bfca5c30b71844]

- [Vortex Positive Direction](vortex-positive-direction.md) — source-listed peer.[^vortex-positive-01bfca5c30b71844]
- [Vortex Spread](vortex-spread.md) — source-listed peer.[^vortex-positive-01bfca5c30b71844]
- [Vortex Negative](vortex-negative.md) — source-listed peer.[^vortex-positive-01bfca5c30b71844]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
[^vortex-positive-01bfca5c30b71844]: [Vortex Positive — source card](../sources/vortex-positive-01bfca5c30b71844.md)
<!-- END GENERATED -->

## Human notes

