---
type: entity
title: Regime Persistent
description: Definition, scale, history, lag, interpretation, and source-listed peers for Regime Persistent.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: regime-persistent-fb1b575803eec72c
  resource: ../sources/regime-persistent-fb1b575803eec72c.md
  title: Regime Persistent — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Regime Persistent
family: Market regime
semantic_contract:
  meaning: 1 when Hurst > 0.55; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: 100 trading observation(s)
  publication_lag_sessions: 0
---

# Regime Persistent

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Regime Persistent`. Family: [Market regime](../concepts/market-regime.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^regime-persistent-fb1b575803eec72c]

1 when Hurst > 0.55; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^regime-persistent-fb1b575803eec72c]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^regime-persistent-fb1b575803eec72c] |
| History / parameters | 100 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^regime-persistent-fb1b575803eec72c] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^regime-persistent-fb1b575803eec72c] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^regime-persistent-fb1b575803eec72c]
- Use the catalog thresholds to describe the historical regime. Regime labels do not specify price direction or guarantee that the regime will persist.[^regime-persistent-fb1b575803eec72c]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^regime-persistent-fb1b575803eec72c]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^regime-persistent-fb1b575803eec72c]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^regime-persistent-fb1b575803eec72c]

- [Hurst Exponent 100D](hurst-exponent-100d.md) — source-listed peer.[^regime-persistent-fb1b575803eec72c]
- [Regime Mean Reverting](regime-mean-reverting.md) — source-listed peer.[^regime-persistent-fb1b575803eec72c]
- [Regime Choppy](regime-choppy.md) — source-listed peer.[^regime-persistent-fb1b575803eec72c]
- [Regime Trending](regime-trending.md) — source-listed peer.[^regime-persistent-fb1b575803eec72c]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^regime-persistent-fb1b575803eec72c]: [Regime Persistent — source card](../sources/regime-persistent-fb1b575803eec72c.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

