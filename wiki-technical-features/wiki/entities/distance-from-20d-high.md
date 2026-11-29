---
type: entity
title: Distance From 20D High
description: Definition, scale, history, lag, interpretation, and source-listed peers for Distance From 20D High.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: distance-from-20d-high-a9d00df8a1572229
  resource: ../sources/distance-from-20d-high-a9d00df8a1572229.md
  title: Distance From 20D High — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Distance From 20D High
family: Historical price position
semantic_contract:
  meaning: (Close - max(High,20)) / max(High,20)
  unit_scale: decimal ratio
  lookback_sessions: 20 trading observation(s)
  publication_lag_sessions: 0
---

# Distance From 20D High

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Distance From 20D High`. Family: [Historical price position](../concepts/historical-price-position.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^distance-from-20d-high-a9d00df8a1572229]

(Close - max(High,20)) / max(High,20)[^technical-feature-catalog-v1-1d2320657b931c88][^distance-from-20d-high-a9d00df8a1572229]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^distance-from-20d-high-a9d00df8a1572229] |
| History / parameters | 20 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^distance-from-20d-high-a9d00df8a1572229] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^distance-from-20d-high-a9d00df8a1572229] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^distance-from-20d-high-a9d00df8a1572229]
- Use the stated historical extreme or rolling distribution as the reference. Proximity to an extreme or a large z-score alone does not establish a future reversal or breakout.[^distance-from-20d-high-a9d00df8a1572229]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^distance-from-20d-high-a9d00df8a1572229]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^distance-from-20d-high-a9d00df8a1572229]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^distance-from-20d-high-a9d00df8a1572229]

- [Distance From 60D High](distance-from-60d-high.md) — source-listed peer.[^distance-from-20d-high-a9d00df8a1572229]
- [Distance From 20D Low](distance-from-20d-low.md) — source-listed peer.[^distance-from-20d-high-a9d00df8a1572229]
- [Distance From 60D Low](distance-from-60d-low.md) — source-listed peer.[^distance-from-20d-high-a9d00df8a1572229]
- [Price ZScore 20D](price-zscore-20d.md) — source-listed peer.[^distance-from-20d-high-a9d00df8a1572229]

### Explicitly named formula inputs

- [Close](close.md) — named in the definition.[^distance-from-20d-high-a9d00df8a1572229]
- [High](high.md) — named in the definition.[^distance-from-20d-high-a9d00df8a1572229]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^distance-from-20d-high-a9d00df8a1572229]: [Distance From 20D High — source card](../sources/distance-from-20d-high-a9d00df8a1572229.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

