---
type: entity
title: Price ZScore 20D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Price ZScore 20D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: price-zscore-20d-faf375113dd47eaa
  resource: ../sources/price-zscore-20d-faf375113dd47eaa.md
  title: Price ZScore 20D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Price ZScore 20D
family: Historical price position
semantic_contract:
  meaning: (Close - mean(Close,20)) / population std(Close,20)
  unit_scale: standard deviations
  lookback_sessions: 20 trading observation(s)
  publication_lag_sessions: 0
---

# Price ZScore 20D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Price ZScore 20D`. Family: [Historical price position](../concepts/historical-price-position.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^price-zscore-20d-faf375113dd47eaa]

(Close - mean(Close,20)) / population std(Close,20)[^technical-feature-catalog-v1-1d2320657b931c88][^price-zscore-20d-faf375113dd47eaa]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | standard deviations[^technical-feature-catalog-v1-1d2320657b931c88][^price-zscore-20d-faf375113dd47eaa] |
| History / parameters | 20 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^price-zscore-20d-faf375113dd47eaa] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^price-zscore-20d-faf375113dd47eaa] |

## Interpretation and limitations

- Interpret the value in standardized units, not percentages. zscore uses rolling population standard deviation (ddof=0); a zero denominator produces null.[^price-zscore-20d-faf375113dd47eaa]
- Use the stated historical extreme or rolling distribution as the reference. Proximity to an extreme or a large z-score alone does not establish a future reversal or breakout.[^price-zscore-20d-faf375113dd47eaa]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^price-zscore-20d-faf375113dd47eaa]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^price-zscore-20d-faf375113dd47eaa]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^price-zscore-20d-faf375113dd47eaa]

- [Price ZScore 60D](price-zscore-60d.md) — source-listed peer.[^price-zscore-20d-faf375113dd47eaa]
- [Distance From 20D Low](distance-from-20d-low.md) — source-listed peer.[^price-zscore-20d-faf375113dd47eaa]
- [Distance From 20D High](distance-from-20d-high.md) — source-listed peer.[^price-zscore-20d-faf375113dd47eaa]
- [Distance From 60D High](distance-from-60d-high.md) — source-listed peer.[^price-zscore-20d-faf375113dd47eaa]

### Explicitly named formula inputs

- [Close](close.md) — named in the definition.[^price-zscore-20d-faf375113dd47eaa]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^price-zscore-20d-faf375113dd47eaa]: [Price ZScore 20D — source card](../sources/price-zscore-20d-faf375113dd47eaa.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

