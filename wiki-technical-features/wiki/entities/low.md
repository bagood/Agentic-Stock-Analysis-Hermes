---
type: entity
title: Low
description: Definition, scale, history, lag, interpretation, and source-listed peers for Low.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: low-a87335acda17fa6a
  resource: ../sources/low-a87335acda17fa6a.md
  title: Low — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Low
family: Raw OHLCV
semantic_contract:
  meaning: Raw session low
  unit_scale: IDR per share
  lookback_sessions: 1 trading observation(s)
  publication_lag_sessions: 0
---

# Low

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Low`. Family: [Raw OHLCV](../concepts/raw-ohlcv.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^low-a87335acda17fa6a]

Raw session low[^technical-feature-catalog-v1-1d2320657b931c88][^low-a87335acda17fa6a]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | IDR per share[^technical-feature-catalog-v1-1d2320657b931c88][^low-a87335acda17fa6a] |
| History / parameters | 1 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^low-a87335acda17fa6a] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^low-a87335acda17fa6a] |

## Interpretation and limitations

- Use the raw session prices and volume as observations. Their definitions alone do not establish adjustment basis or future price movement.[^low-a87335acda17fa6a]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^low-a87335acda17fa6a]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^low-a87335acda17fa6a]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^low-a87335acda17fa6a]

- [Open](open.md) — source-listed peer.[^low-a87335acda17fa6a]
- [Volume](volume.md) — source-listed peer.[^low-a87335acda17fa6a]
- [Close](close.md) — source-listed peer.[^low-a87335acda17fa6a]
- [High](high.md) — source-listed peer.[^low-a87335acda17fa6a]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^low-a87335acda17fa6a]: [Low — source card](../sources/low-a87335acda17fa6a.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

