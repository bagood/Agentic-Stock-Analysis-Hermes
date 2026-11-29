---
type: entity
title: Realized Volatility 60D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Realized Volatility 60D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: realized-volatility-60d-a3a0424c807130a7
  resource: ../sources/realized-volatility-60d-a3a0424c807130a7.md
  title: Realized Volatility 60D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Realized Volatility 60D
family: Volatility
semantic_contract:
  meaning: population std(log return 1D,60) * sqrt(252)
  unit_scale: annualized decimal volatility
  lookback_sessions: 60 returns plus prior close
  publication_lag_sessions: 0
---

# Realized Volatility 60D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Realized Volatility 60D`. Family: [Volatility](../concepts/volatility.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^realized-volatility-60d-a3a0424c807130a7]

population std(log return 1D,60) * sqrt(252)[^technical-feature-catalog-v1-1d2320657b931c88][^realized-volatility-60d-a3a0424c807130a7]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | annualized decimal volatility[^technical-feature-catalog-v1-1d2320657b931c88][^realized-volatility-60d-a3a0424c807130a7] |
| History / parameters | 60 returns plus prior close[^technical-feature-catalog-v1-1d2320657b931c88][^realized-volatility-60d-a3a0424c807130a7] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^realized-volatility-60d-a3a0424c807130a7] |

## Interpretation and limitations

- Read 0.20 as 20% annualized volatility. The sqrt(252) factor annualizes the historical estimate; it is not a 5-, 10-, or 20-session expected return.[^realized-volatility-60d-a3a0424c807130a7]
- Use these features for movement magnitude and comparisons across lookbacks. Volatility alone does not identify price direction.[^realized-volatility-60d-a3a0424c807130a7]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^realized-volatility-60d-a3a0424c807130a7]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^realized-volatility-60d-a3a0424c807130a7]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^realized-volatility-60d-a3a0424c807130a7]

- [Realized Volatility 20D](realized-volatility-20d.md) — source-listed peer.[^realized-volatility-60d-a3a0424c807130a7]
- [Realized Volatility 5D](realized-volatility-5d.md) — source-listed peer.[^realized-volatility-60d-a3a0424c807130a7]
- [Volatility 20D to 60D Ratio](volatility-20d-to-60d-ratio.md) — source-listed peer.[^realized-volatility-60d-a3a0424c807130a7]
- [Volatility 5D to 20D Ratio](volatility-5d-to-20d-ratio.md) — source-listed peer.[^realized-volatility-60d-a3a0424c807130a7]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^realized-volatility-60d-a3a0424c807130a7]: [Realized Volatility 60D — source card](../sources/realized-volatility-60d-a3a0424c807130a7.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

