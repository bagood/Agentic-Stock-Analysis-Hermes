---
type: entity
title: Width Donchian Increasing
description: Definition, scale, history, lag, interpretation, and source-listed peers for Width Donchian Increasing.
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
- id: width-donchian-increasing-73b58236af259c34
  resource: ../sources/width-donchian-increasing-73b58236af259c34.md
  title: Width Donchian Increasing — source card
feature_name: Width Donchian Increasing
family: Donchian channel
semantic_contract:
  meaning: 1 when normalized least-squares slope of previous 5 widths > 0; 0 otherwise. Generator comparisons can yield 0
    during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: 20; plus prior 5-row slope
  publication_lag_sessions: 0
---

# Width Donchian Increasing

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Width Donchian Increasing`. Family: [Donchian channel](../concepts/donchian-channel.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^width-donchian-increasing-73b58236af259c34]

1 when normalized least-squares slope of previous 5 widths > 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^width-donchian-increasing-73b58236af259c34]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^width-donchian-increasing-73b58236af259c34] |
| History / parameters | 20; plus prior 5-row slope[^technical-feature-catalog-v1-1d2320657b931c88][^width-donchian-increasing-73b58236af259c34] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^width-donchian-increasing-73b58236af259c34] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^width-donchian-increasing-73b58236af259c34]
- Distinguish position within the channel from channel width. Width expansion or contraction alone does not identify price direction.[^width-donchian-increasing-73b58236af259c34]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^width-donchian-increasing-73b58236af259c34]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^width-donchian-increasing-73b58236af259c34]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^width-donchian-increasing-73b58236af259c34]

- [Donchian Width](donchian-width.md) — source-listed peer.[^width-donchian-increasing-73b58236af259c34]
- [Width Donchian Decreasing](width-donchian-decreasing.md) — source-listed peer.[^width-donchian-increasing-73b58236af259c34]
- [Donchian Oversold](donchian-oversold.md) — source-listed peer.[^width-donchian-increasing-73b58236af259c34]
- [Donchian Overbought](donchian-overbought.md) — source-listed peer.[^width-donchian-increasing-73b58236af259c34]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
[^width-donchian-increasing-73b58236af259c34]: [Width Donchian Increasing — source card](../sources/width-donchian-increasing-73b58236af259c34.md)
<!-- END GENERATED -->

## Human notes

