---
type: entity
title: Stochastic K Minus D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Stochastic K Minus D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: stochastic-k-minus-d-762eab66ba7774c3
  resource: ../sources/stochastic-k-minus-d-762eab66ba7774c3.md
  title: Stochastic K Minus D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Stochastic K Minus D
family: Stochastic oscillator
semantic_contract:
  meaning: K - D
  unit_scale: points; K/D 0..100; J and spread may exceed that range
  lookback_sessions: 14/3/3
  publication_lag_sessions: 0
---

# Stochastic K Minus D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Stochastic K Minus D`. Family: [Stochastic oscillator](../concepts/stochastic-oscillator.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^stochastic-k-minus-d-762eab66ba7774c3]

K - D[^technical-feature-catalog-v1-1d2320657b931c88][^stochastic-k-minus-d-762eab66ba7774c3]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | points; K/D 0..100; J and spread may exceed that range[^technical-feature-catalog-v1-1d2320657b931c88][^stochastic-k-minus-d-762eab66ba7774c3] |
| History / parameters | 14/3/3[^technical-feature-catalog-v1-1d2320657b931c88][^stochastic-k-minus-d-762eab66ba7774c3] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^stochastic-k-minus-d-762eab66ba7774c3] |

## Interpretation and limitations

- Distinguish K, D, J, and K-minus-D. The catalog range for K/D does not constrain J or their spread to 0..100.[^stochastic-k-minus-d-762eab66ba7774c3]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^stochastic-k-minus-d-762eab66ba7774c3]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^stochastic-k-minus-d-762eab66ba7774c3]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^stochastic-k-minus-d-762eab66ba7774c3]

- [Stochastic K Value](stochastic-k-value.md) — source-listed peer.[^stochastic-k-minus-d-762eab66ba7774c3]
- [Stochastic D Value](stochastic-d-value.md) — source-listed peer.[^stochastic-k-minus-d-762eab66ba7774c3]
- [Stochastic Oscillator Oversold](stochastic-oscillator-oversold.md) — source-listed peer.[^stochastic-k-minus-d-762eab66ba7774c3]
- [Stochastic J](stochastic-j.md) — source-listed peer.[^stochastic-k-minus-d-762eab66ba7774c3]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^stochastic-k-minus-d-762eab66ba7774c3]: [Stochastic K Minus D — source card](../sources/stochastic-k-minus-d-762eab66ba7774c3.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

