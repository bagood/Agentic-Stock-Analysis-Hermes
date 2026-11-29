---
type: entity
title: Directional Index Spread
description: Definition, scale, history, lag, interpretation, and source-listed peers for Directional Index Spread.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: directional-index-spread-6620e26fa41d240d
  resource: ../sources/directional-index-spread-6620e26fa41d240d.md
  title: Directional Index Spread — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Directional Index Spread
family: Directional movement and ADX
semantic_contract:
  meaning: Plus Directional Index - Minus Directional Index
  unit_scale: points
  lookback_sessions: 14 trading observation(s)
  publication_lag_sessions: 0
---

# Directional Index Spread

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Directional Index Spread`. Family: [Directional movement and ADX](../concepts/directional-movement-and-adx.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^directional-index-spread-6620e26fa41d240d]

Plus Directional Index - Minus Directional Index[^technical-feature-catalog-v1-1d2320657b931c88][^directional-index-spread-6620e26fa41d240d]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | points[^technical-feature-catalog-v1-1d2320657b931c88][^directional-index-spread-6620e26fa41d240d] |
| History / parameters | 14 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^directional-index-spread-6620e26fa41d240d] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^directional-index-spread-6620e26fa41d240d] |

## Interpretation and limitations

- Preserve point units. For subtraction or change features, the sign follows the ordering in the definition and is not a percentage return.[^directional-index-spread-6620e26fa41d240d]
- Separate directional balance (Plus versus Minus Directional Index) from trend strength (ADX/ADXR). Strength alone does not specify a rising or falling price trend.[^directional-index-spread-6620e26fa41d240d]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^directional-index-spread-6620e26fa41d240d]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^directional-index-spread-6620e26fa41d240d]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^directional-index-spread-6620e26fa41d240d]

- [Plus Directional Index](plus-directional-index.md) — source-listed peer.[^directional-index-spread-6620e26fa41d240d]
- [Minus Directional Index](minus-directional-index.md) — source-listed peer.[^directional-index-spread-6620e26fa41d240d]
- [ADX Strong Trend](adx-strong-trend.md) — source-listed peer.[^directional-index-spread-6620e26fa41d240d]
- [Positive Direction](positive-direction.md) — source-listed peer.[^directional-index-spread-6620e26fa41d240d]

### Explicitly named formula inputs

- [Plus Directional Index](plus-directional-index.md) — named in the definition.[^directional-index-spread-6620e26fa41d240d]
- [Minus Directional Index](minus-directional-index.md) — named in the definition.[^directional-index-spread-6620e26fa41d240d]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^directional-index-spread-6620e26fa41d240d]: [Directional Index Spread — source card](../sources/directional-index-spread-6620e26fa41d240d.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

