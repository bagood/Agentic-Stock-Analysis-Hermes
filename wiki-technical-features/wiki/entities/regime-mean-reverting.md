---
type: entity
title: Regime Mean Reverting
description: Definition, scale, history, lag, interpretation, and source-listed peers for Regime Mean Reverting.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: regime-mean-reverting-8fba8ed0d687df08
  resource: ../sources/regime-mean-reverting-8fba8ed0d687df08.md
  title: Regime Mean Reverting — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Regime Mean Reverting
family: Market regime
semantic_contract:
  meaning: 1 when Hurst < 0.45; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: 100 trading observation(s)
  publication_lag_sessions: 0
---

# Regime Mean Reverting

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Regime Mean Reverting`. Family: [Market regime](../concepts/market-regime.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^regime-mean-reverting-8fba8ed0d687df08]

1 when Hurst < 0.45; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^regime-mean-reverting-8fba8ed0d687df08]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^regime-mean-reverting-8fba8ed0d687df08] |
| History / parameters | 100 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^regime-mean-reverting-8fba8ed0d687df08] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^regime-mean-reverting-8fba8ed0d687df08] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^regime-mean-reverting-8fba8ed0d687df08]
- Use the catalog thresholds to describe the historical regime. Regime labels do not specify price direction or guarantee that the regime will persist.[^regime-mean-reverting-8fba8ed0d687df08]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^regime-mean-reverting-8fba8ed0d687df08]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^regime-mean-reverting-8fba8ed0d687df08]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^regime-mean-reverting-8fba8ed0d687df08]

- [Hurst Exponent 100D](hurst-exponent-100d.md) — source-listed peer.[^regime-mean-reverting-8fba8ed0d687df08]
- [Regime Persistent](regime-persistent.md) — source-listed peer.[^regime-mean-reverting-8fba8ed0d687df08]
- [Regime Choppy](regime-choppy.md) — source-listed peer.[^regime-mean-reverting-8fba8ed0d687df08]
- [Regime Trending](regime-trending.md) — source-listed peer.[^regime-mean-reverting-8fba8ed0d687df08]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^regime-mean-reverting-8fba8ed0d687df08]: [Regime Mean Reverting — source card](../sources/regime-mean-reverting-8fba8ed0d687df08.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

