---
type: entity
title: ADL Change 5D Normalized
description: Definition, scale, history, lag, interpretation, and source-listed peers for ADL Change 5D Normalized.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: adl-change-5d-normalized-3e28b6989553083b
  resource: ../sources/adl-change-5d-normalized-3e28b6989553083b.md
  title: ADL Change 5D Normalized — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: ADL Change 5D Normalized
family: Accumulation Distribution Line
semantic_contract:
  meaning: (ADL(t)-ADL(t-5)) / mean(abs(ADL),20)
  unit_scale: dimensionless ratio
  lookback_sessions: cumulative history plus 20 rows and 5-row difference
  publication_lag_sessions: 0
---

# ADL Change 5D Normalized

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `ADL Change 5D Normalized`. Family: [Accumulation Distribution Line](../concepts/accumulation-distribution-line.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^adl-change-5d-normalized-3e28b6989553083b]

(ADL(t)-ADL(t-5)) / mean(abs(ADL),20)[^technical-feature-catalog-v1-1d2320657b931c88][^adl-change-5d-normalized-3e28b6989553083b]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | dimensionless ratio[^technical-feature-catalog-v1-1d2320657b931c88][^adl-change-5d-normalized-3e28b6989553083b] |
| History / parameters | cumulative history plus 20 rows and 5-row difference[^technical-feature-catalog-v1-1d2320657b931c88][^adl-change-5d-normalized-3e28b6989553083b] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^adl-change-5d-normalized-3e28b6989553083b] |

## Interpretation and limitations

- Interpret the ratio using its stated numerator and denominator. A value of 1 is equality of those quantities, not automatically a neutral market signal.[^adl-change-5d-normalized-3e28b6989553083b]
- Distinguish cumulative ADL slope from its normalized change. These features depend on cumulative history and are not raw money-flow amounts.[^adl-change-5d-normalized-3e28b6989553083b]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^adl-change-5d-normalized-3e28b6989553083b]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^adl-change-5d-normalized-3e28b6989553083b]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^adl-change-5d-normalized-3e28b6989553083b]

- [Accumulation Distribution Line Increasing](accumulation-distribution-line-increasing.md) — source-listed peer.[^adl-change-5d-normalized-3e28b6989553083b]
- [Accumulation Distribution Line Decreasing](accumulation-distribution-line-decreasing.md) — source-listed peer.[^adl-change-5d-normalized-3e28b6989553083b]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^adl-change-5d-normalized-3e28b6989553083b]: [ADL Change 5D Normalized — source card](../sources/adl-change-5d-normalized-3e28b6989553083b.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

