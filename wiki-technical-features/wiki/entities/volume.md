---
type: entity
title: Volume
description: Definition, scale, history, lag, interpretation, and source-listed peers for Volume.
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
- id: volume-2680fdb2783b68cc
  resource: ../sources/volume-2680fdb2783b68cc.md
  title: Volume — source card
feature_name: Volume
family: Raw OHLCV
semantic_contract:
  meaning: Raw session volume
  unit_scale: shares
  lookback_sessions: 1 trading observation(s)
  publication_lag_sessions: 0
---

# Volume

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Volume`. Family: [Raw OHLCV](../concepts/raw-ohlcv.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^volume-2680fdb2783b68cc]

Raw session volume[^technical-feature-catalog-v1-1d2320657b931c88][^volume-2680fdb2783b68cc]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | shares[^technical-feature-catalog-v1-1d2320657b931c88][^volume-2680fdb2783b68cc] |
| History / parameters | 1 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^volume-2680fdb2783b68cc] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^volume-2680fdb2783b68cc] |

## Interpretation and limitations

- Use the raw session prices and volume as observations. Their definitions alone do not establish adjustment basis or future price movement.[^volume-2680fdb2783b68cc]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^volume-2680fdb2783b68cc]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^volume-2680fdb2783b68cc]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^volume-2680fdb2783b68cc]

- [Open](open.md) — source-listed peer.[^volume-2680fdb2783b68cc]
- [Low](low.md) — source-listed peer.[^volume-2680fdb2783b68cc]
- [Close](close.md) — source-listed peer.[^volume-2680fdb2783b68cc]
- [High](high.md) — source-listed peer.[^volume-2680fdb2783b68cc]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
[^volume-2680fdb2783b68cc]: [Volume — source card](../sources/volume-2680fdb2783b68cc.md)
<!-- END GENERATED -->

## Human notes

