---
type: entity
title: Choppiness Index 14D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Choppiness Index 14D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: choppiness-index-14d-f89f33098a155758
  resource: ../sources/choppiness-index-14d-f89f33098a155758.md
  title: Choppiness Index 14D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Choppiness Index 14D
family: Market regime
semantic_contract:
  meaning: Choppiness index
  unit_scale: index points 0..100
  lookback_sessions: 14 trading observation(s)
  publication_lag_sessions: 0
---

# Choppiness Index 14D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Choppiness Index 14D`. Family: [Market regime](../concepts/market-regime.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^choppiness-index-14d-f89f33098a155758]

Choppiness index[^technical-feature-catalog-v1-1d2320657b931c88][^choppiness-index-14d-f89f33098a155758]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | index points 0..100[^technical-feature-catalog-v1-1d2320657b931c88][^choppiness-index-14d-f89f33098a155758] |
| History / parameters | 14 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^choppiness-index-14d-f89f33098a155758] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^choppiness-index-14d-f89f33098a155758] |

## Interpretation and limitations

- Use the catalog thresholds to describe the historical regime. Regime labels do not specify price direction or guarantee that the regime will persist.[^choppiness-index-14d-f89f33098a155758]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^choppiness-index-14d-f89f33098a155758]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^choppiness-index-14d-f89f33098a155758]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^choppiness-index-14d-f89f33098a155758]

- [Hurst Exponent 100D](hurst-exponent-100d.md) — source-listed peer.[^choppiness-index-14d-f89f33098a155758]
- [Regime Persistent](regime-persistent.md) — source-listed peer.[^choppiness-index-14d-f89f33098a155758]
- [Regime Choppy](regime-choppy.md) — source-listed peer.[^choppiness-index-14d-f89f33098a155758]
- [Regime Mean Reverting](regime-mean-reverting.md) — source-listed peer.[^choppiness-index-14d-f89f33098a155758]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^choppiness-index-14d-f89f33098a155758]: [Choppiness Index 14D — source card](../sources/choppiness-index-14d-f89f33098a155758.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

