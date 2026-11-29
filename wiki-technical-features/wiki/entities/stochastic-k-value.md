---
type: entity
title: Stochastic K Value
description: Definition, scale, history, lag, interpretation, and source-listed peers for Stochastic K Value.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: stochastic-k-value-20500022c94f93e0
  resource: ../sources/stochastic-k-value-20500022c94f93e0.md
  title: Stochastic K Value — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Stochastic K Value
family: Stochastic oscillator
semantic_contract:
  meaning: Smoothed stochastic K oscillator
  unit_scale: points; K/D 0..100; J and spread may exceed that range
  lookback_sessions: 14/3/3
  publication_lag_sessions: 0
---

# Stochastic K Value

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Stochastic K Value`. Family: [Stochastic oscillator](../concepts/stochastic-oscillator.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^stochastic-k-value-20500022c94f93e0]

Smoothed stochastic K oscillator[^technical-feature-catalog-v1-1d2320657b931c88][^stochastic-k-value-20500022c94f93e0]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | points; K/D 0..100; J and spread may exceed that range[^technical-feature-catalog-v1-1d2320657b931c88][^stochastic-k-value-20500022c94f93e0] |
| History / parameters | 14/3/3[^technical-feature-catalog-v1-1d2320657b931c88][^stochastic-k-value-20500022c94f93e0] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^stochastic-k-value-20500022c94f93e0] |

## Interpretation and limitations

- Distinguish K, D, J, and K-minus-D. The catalog range for K/D does not constrain J or their spread to 0..100.[^stochastic-k-value-20500022c94f93e0]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^stochastic-k-value-20500022c94f93e0]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^stochastic-k-value-20500022c94f93e0]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^stochastic-k-value-20500022c94f93e0]

- [Stochastic K Minus D](stochastic-k-minus-d.md) — source-listed peer.[^stochastic-k-value-20500022c94f93e0]
- [Stochastic D Value](stochastic-d-value.md) — source-listed peer.[^stochastic-k-value-20500022c94f93e0]
- [Stochastic Oscillator Oversold](stochastic-oscillator-oversold.md) — source-listed peer.[^stochastic-k-value-20500022c94f93e0]
- [Stochastic J](stochastic-j.md) — source-listed peer.[^stochastic-k-value-20500022c94f93e0]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^stochastic-k-value-20500022c94f93e0]: [Stochastic K Value — source card](../sources/stochastic-k-value-20500022c94f93e0.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

