---
type: entity
title: OBV Change 5D Normalized
description: Definition, scale, history, lag, interpretation, and source-listed peers for OBV Change 5D Normalized.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: obv-change-5d-normalized-346855859db0b4ed
  resource: ../sources/obv-change-5d-normalized-346855859db0b4ed.md
  title: OBV Change 5D Normalized — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: OBV Change 5D Normalized
family: On Balance Volume
semantic_contract:
  meaning: (OBV(t)-OBV(t-5)) / mean(abs(OBV),20)
  unit_scale: dimensionless ratio
  lookback_sessions: cumulative history plus 20 rows and 5-row difference
  publication_lag_sessions: 0
---

# OBV Change 5D Normalized

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `OBV Change 5D Normalized`. Family: [On Balance Volume](../concepts/on-balance-volume.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^obv-change-5d-normalized-346855859db0b4ed]

(OBV(t)-OBV(t-5)) / mean(abs(OBV),20)[^technical-feature-catalog-v1-1d2320657b931c88][^obv-change-5d-normalized-346855859db0b4ed]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | dimensionless ratio[^technical-feature-catalog-v1-1d2320657b931c88][^obv-change-5d-normalized-346855859db0b4ed] |
| History / parameters | cumulative history plus 20 rows and 5-row difference[^technical-feature-catalog-v1-1d2320657b931c88][^obv-change-5d-normalized-346855859db0b4ed] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^obv-change-5d-normalized-346855859db0b4ed] |

## Interpretation and limitations

- Interpret the ratio using its stated numerator and denominator. A value of 1 is equality of those quantities, not automatically a neutral market signal.[^obv-change-5d-normalized-346855859db0b4ed]
- Distinguish cumulative OBV slope, its ratio to a moving average, and normalized change. Cumulative history and denominator choice affect interpretation.[^obv-change-5d-normalized-346855859db0b4ed]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^obv-change-5d-normalized-346855859db0b4ed]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^obv-change-5d-normalized-346855859db0b4ed]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^obv-change-5d-normalized-346855859db0b4ed]

- [OBV to MA20 Ratio](obv-to-ma20-ratio.md) — source-listed peer.[^obv-change-5d-normalized-346855859db0b4ed]
- [On Balance Volume Increasing](on-balance-volume-increasing.md) — source-listed peer.[^obv-change-5d-normalized-346855859db0b4ed]
- [On Balance Volume Decreasing](on-balance-volume-decreasing.md) — source-listed peer.[^obv-change-5d-normalized-346855859db0b4ed]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^obv-change-5d-normalized-346855859db0b4ed]: [OBV Change 5D Normalized — source card](../sources/obv-change-5d-normalized-346855859db0b4ed.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

