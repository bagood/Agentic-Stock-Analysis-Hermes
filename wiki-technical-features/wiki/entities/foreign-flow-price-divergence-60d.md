---
type: entity
title: Foreign Flow Price Divergence 60D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Foreign Flow Price Divergence 60D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: foreign-flow-price-divergence-60d-abaadf8afa4566ff
  resource: ../sources/foreign-flow-price-divergence-60d-abaadf8afa4566ff.md
  title: Foreign Flow Price Divergence 60D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Foreign Flow Price Divergence 60D
family: Foreign flow
semantic_contract:
  meaning: zscore(Net Intensity 1D,60) - zscore(log return 1D,60)
  unit_scale: standard-deviation difference
  lookback_sessions: 60 plus prior close
  publication_lag_sessions: 1
---

# Foreign Flow Price Divergence 60D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Foreign Flow Price Divergence 60D`. Family: [Foreign flow](../concepts/foreign-flow.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-flow-price-divergence-60d-abaadf8afa4566ff]

zscore(Net Intensity 1D,60) - zscore(log return 1D,60)[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-flow-price-divergence-60d-abaadf8afa4566ff]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | standard-deviation difference[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-flow-price-divergence-60d-abaadf8afa4566ff] |
| History / parameters | 60 plus prior close[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-flow-price-divergence-60d-abaadf8afa4566ff] |
| Publication lag (sessions) | 1[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-flow-price-divergence-60d-abaadf8afa4566ff] |

## Interpretation and limitations

- Interpret the value in standardized units, not percentages. zscore uses rolling population standard deviation (ddof=0); a zero denominator produces null.[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]
- Positive means the flow z-score exceeds the return z-score; negative means the reverse. This is a standardized difference, not a return estimate.[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]

- [Foreign Net Intensity 1D](foreign-net-intensity-1d.md) — source-listed peer.[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]
- [Log Return 1D](log-return-1d.md) — source-listed peer.[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]
- [Foreign Flow Return Correlation 60D](foreign-flow-return-correlation-60d.md) — source-listed peer.[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]
- [Foreign Net Intensity 60D](foreign-net-intensity-60d.md) — source-listed peer.[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]: [Foreign Flow Price Divergence 60D — source card](../sources/foreign-flow-price-divergence-60d-abaadf8afa4566ff.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

