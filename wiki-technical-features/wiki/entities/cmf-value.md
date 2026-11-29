---
type: entity
title: CMF Value
description: Definition, scale, history, lag, interpretation, and source-listed peers for CMF Value.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: cmf-value-f4507f69b72ac157
  resource: ../sources/cmf-value-f4507f69b72ac157.md
  title: CMF Value — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: CMF Value
family: Chaikin Money Flow
semantic_contract:
  meaning: Sum(money-flow multiplier * Volume,20) / sum(Volume,20)
  unit_scale: dimensionless ratio
  lookback_sessions: 20 trading observation(s)
  publication_lag_sessions: 0
---

# CMF Value

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `CMF Value`. Family: [Chaikin Money Flow](../concepts/chaikin-money-flow.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^cmf-value-f4507f69b72ac157]

Sum(money-flow multiplier * Volume,20) / sum(Volume,20)[^technical-feature-catalog-v1-1d2320657b931c88][^cmf-value-f4507f69b72ac157]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | dimensionless ratio[^technical-feature-catalog-v1-1d2320657b931c88][^cmf-value-f4507f69b72ac157] |
| History / parameters | 20 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^cmf-value-f4507f69b72ac157] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^cmf-value-f4507f69b72ac157] |

## Interpretation and limitations

- Interpret the ratio using its stated numerator and denominator. A value of 1 is equality of those quantities, not automatically a neutral market signal.[^cmf-value-f4507f69b72ac157]
- Distinguish CMF level, change, threshold flags, and zero-touch/crossover events. A crossover event alone does not specify its direction.[^cmf-value-f4507f69b72ac157]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^cmf-value-f4507f69b72ac157]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^cmf-value-f4507f69b72ac157]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^cmf-value-f4507f69b72ac157]

- [Volume](volume.md) — source-listed peer.[^cmf-value-f4507f69b72ac157]
- [Strong Negative CMF](strong-negative-cmf.md) — source-listed peer.[^cmf-value-f4507f69b72ac157]
- [Strong Positive CMF](strong-positive-cmf.md) — source-listed peer.[^cmf-value-f4507f69b72ac157]
- [CMF Change 5D](cmf-change-5d.md) — source-listed peer.[^cmf-value-f4507f69b72ac157]

### Explicitly named formula inputs

- [Volume](volume.md) — named in the definition.[^cmf-value-f4507f69b72ac157]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^cmf-value-f4507f69b72ac157]: [CMF Value — source card](../sources/cmf-value-f4507f69b72ac157.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

