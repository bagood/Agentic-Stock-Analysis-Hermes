---
type: entity
title: Non Regular Volume ZScore 5D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Non Regular Volume ZScore 5D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: non-regular-volume-zscore-5d-5d392c76cc8d22dc
  resource: ../sources/non-regular-volume-zscore-5d-5d392c76cc8d22dc.md
  title: Non Regular Volume ZScore 5D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Non Regular Volume ZScore 5D
family: Non-regular trading
semantic_contract:
  meaning: zscore(Non Regular Volume,5)
  unit_scale: standard deviations
  lookback_sessions: 5 trading observation(s)
  publication_lag_sessions: 1
---

# Non Regular Volume ZScore 5D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Non Regular Volume ZScore 5D`. Family: [Non-regular trading](../concepts/non-regular-trading.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-volume-zscore-5d-5d392c76cc8d22dc]

zscore(Non Regular Volume,5)[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-volume-zscore-5d-5d392c76cc8d22dc]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | standard deviations[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-volume-zscore-5d-5d392c76cc8d22dc] |
| History / parameters | 5 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-volume-zscore-5d-5d392c76cc8d22dc] |
| Publication lag (sessions) | 1[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-volume-zscore-5d-5d392c76cc8d22dc] |

## Interpretation and limitations

- Interpret the value in standardized units, not percentages. zscore uses rolling population standard deviation (ddof=0); a zero denominator produces null.[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]
- Keep non-regular activity separate from regular-session activity. Shares, standardized activity, and average trade size describe activity without identifying buying or selling direction.[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]

- [Volume](volume.md) — source-listed peer.[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]
- [Non Regular Volume ZScore 20D](non-regular-volume-zscore-20d.md) — source-listed peer.[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]
- [Non Regular Volume ZScore 60D](non-regular-volume-zscore-60d.md) — source-listed peer.[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]
- [Non Regular Frequency ZScore 5D](non-regular-frequency-zscore-5d.md) — source-listed peer.[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]

### Explicitly named formula inputs

- `Non Regular Volume` — named auxiliary input; no standalone catalog field contract or CSV-column guarantee is supplied.[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^non-regular-volume-zscore-5d-5d392c76cc8d22dc]: [Non Regular Volume ZScore 5D — source card](../sources/non-regular-volume-zscore-5d-5d392c76cc8d22dc.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

