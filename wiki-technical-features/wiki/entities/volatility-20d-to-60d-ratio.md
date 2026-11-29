---
type: entity
title: Volatility 20D to 60D Ratio
description: Definition, scale, history, lag, interpretation, and source-listed peers for Volatility 20D to 60D Ratio.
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
- id: volatility-20d-to-60d-ratio-f3d971a087721d87
  resource: ../sources/volatility-20d-to-60d-ratio-f3d971a087721d87.md
  title: Volatility 20D to 60D Ratio — source card
feature_name: Volatility 20D to 60D Ratio
family: Volatility
semantic_contract:
  meaning: Realized Volatility 20D / Realized Volatility 60D
  unit_scale: dimensionless ratio
  lookback_sessions: 60 returns plus prior close
  publication_lag_sessions: 0
---

# Volatility 20D to 60D Ratio

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Volatility 20D to 60D Ratio`. Family: [Volatility](../concepts/volatility.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^volatility-20d-to-60d-ratio-f3d971a087721d87]

Realized Volatility 20D / Realized Volatility 60D[^technical-feature-catalog-v1-1d2320657b931c88][^volatility-20d-to-60d-ratio-f3d971a087721d87]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | dimensionless ratio[^technical-feature-catalog-v1-1d2320657b931c88][^volatility-20d-to-60d-ratio-f3d971a087721d87] |
| History / parameters | 60 returns plus prior close[^technical-feature-catalog-v1-1d2320657b931c88][^volatility-20d-to-60d-ratio-f3d971a087721d87] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^volatility-20d-to-60d-ratio-f3d971a087721d87] |

## Interpretation and limitations

- Interpret the ratio using its stated numerator and denominator. A value of 1 is equality of those quantities, not automatically a neutral market signal.[^volatility-20d-to-60d-ratio-f3d971a087721d87]
- Use these features for movement magnitude and comparisons across lookbacks. Volatility alone does not identify price direction.[^volatility-20d-to-60d-ratio-f3d971a087721d87]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^volatility-20d-to-60d-ratio-f3d971a087721d87]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^volatility-20d-to-60d-ratio-f3d971a087721d87]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^volatility-20d-to-60d-ratio-f3d971a087721d87]

- [Realized Volatility 20D](realized-volatility-20d.md) — source-listed peer.[^volatility-20d-to-60d-ratio-f3d971a087721d87]
- [Realized Volatility 60D](realized-volatility-60d.md) — source-listed peer.[^volatility-20d-to-60d-ratio-f3d971a087721d87]
- [Volatility 5D to 20D Ratio](volatility-5d-to-20d-ratio.md) — source-listed peer.[^volatility-20d-to-60d-ratio-f3d971a087721d87]
- [Realized Volatility 5D](realized-volatility-5d.md) — source-listed peer.[^volatility-20d-to-60d-ratio-f3d971a087721d87]

### Explicitly named formula inputs

- [Realized Volatility 20D](realized-volatility-20d.md) — named in the definition.[^volatility-20d-to-60d-ratio-f3d971a087721d87]
- [Realized Volatility 60D](realized-volatility-60d.md) — named in the definition.[^volatility-20d-to-60d-ratio-f3d971a087721d87]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
[^volatility-20d-to-60d-ratio-f3d971a087721d87]: [Volatility 20D to 60D Ratio — source card](../sources/volatility-20d-to-60d-ratio-f3d971a087721d87.md)
<!-- END GENERATED -->

## Human notes

