---
type: entity
title: Non Regular Average Trade Value 1D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Non Regular Average Trade Value
  1D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: non-regular-average-trade-value-1d-5599ec6f8de0875a
  resource: ../sources/non-regular-average-trade-value-1d-5599ec6f8de0875a.md
  title: Non Regular Average Trade Value 1D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Non Regular Average Trade Value 1D
family: Non-regular trading
semantic_contract:
  meaning: Non Regular Value / Non Regular Frequency
  unit_scale: IDR per trade
  lookback_sessions: 1 trading observation(s)
  publication_lag_sessions: 1
---

# Non Regular Average Trade Value 1D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Non Regular Average Trade Value 1D`. Family: [Non-regular trading](../concepts/non-regular-trading.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-average-trade-value-1d-5599ec6f8de0875a]

Non Regular Value / Non Regular Frequency[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-average-trade-value-1d-5599ec6f8de0875a]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | IDR per trade[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-average-trade-value-1d-5599ec6f8de0875a] |
| History / parameters | 1 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-average-trade-value-1d-5599ec6f8de0875a] |
| Publication lag (sessions) | 1[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-average-trade-value-1d-5599ec6f8de0875a] |

## Interpretation and limitations

- Keep non-regular activity separate from regular-session activity. Shares, standardized activity, and average trade size describe activity without identifying buying or selling direction.[^non-regular-average-trade-value-1d-5599ec6f8de0875a]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^non-regular-average-trade-value-1d-5599ec6f8de0875a]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^non-regular-average-trade-value-1d-5599ec6f8de0875a]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^non-regular-average-trade-value-1d-5599ec6f8de0875a]

- [Non Regular Average Trade Volume 1D](non-regular-average-trade-volume-1d.md) — source-listed peer.[^non-regular-average-trade-value-1d-5599ec6f8de0875a]
- [Non Regular Value Share 1D](non-regular-value-share-1d.md) — source-listed peer.[^non-regular-average-trade-value-1d-5599ec6f8de0875a]
- [Non Regular Volume Share 1D](non-regular-volume-share-1d.md) — source-listed peer.[^non-regular-average-trade-value-1d-5599ec6f8de0875a]
- [Non Regular Value Share 20D](non-regular-value-share-20d.md) — source-listed peer.[^non-regular-average-trade-value-1d-5599ec6f8de0875a]

### Explicitly named formula inputs

- `Non Regular Value` — named auxiliary input; no standalone catalog field contract or CSV-column guarantee is supplied.[^non-regular-average-trade-value-1d-5599ec6f8de0875a]
- `Non Regular Frequency` — named auxiliary input; no standalone catalog field contract or CSV-column guarantee is supplied.[^non-regular-average-trade-value-1d-5599ec6f8de0875a]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^non-regular-average-trade-value-1d-5599ec6f8de0875a]: [Non Regular Average Trade Value 1D — source card](../sources/non-regular-average-trade-value-1d-5599ec6f8de0875a.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

