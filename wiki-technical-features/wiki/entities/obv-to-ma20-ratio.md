---
type: entity
title: OBV to MA20 Ratio
description: Definition, scale, history, lag, interpretation, and source-listed peers for OBV to MA20 Ratio.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: obv-to-ma20-ratio-c2d23566c19a630d
  resource: ../sources/obv-to-ma20-ratio-c2d23566c19a630d.md
  title: OBV to MA20 Ratio — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: OBV to MA20 Ratio
family: On Balance Volume
semantic_contract:
  meaning: OBV / mean(OBV,20)
  unit_scale: dimensionless ratio
  lookback_sessions: cumulative history plus 20 rows
  publication_lag_sessions: 0
---

# OBV to MA20 Ratio

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `OBV to MA20 Ratio`. Family: [On Balance Volume](../concepts/on-balance-volume.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^obv-to-ma20-ratio-c2d23566c19a630d]

OBV / mean(OBV,20)[^technical-feature-catalog-v1-1d2320657b931c88][^obv-to-ma20-ratio-c2d23566c19a630d]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | dimensionless ratio[^technical-feature-catalog-v1-1d2320657b931c88][^obv-to-ma20-ratio-c2d23566c19a630d] |
| History / parameters | cumulative history plus 20 rows[^technical-feature-catalog-v1-1d2320657b931c88][^obv-to-ma20-ratio-c2d23566c19a630d] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^obv-to-ma20-ratio-c2d23566c19a630d] |

## Interpretation and limitations

- Interpret the ratio using its stated numerator and denominator. A value of 1 is equality of those quantities, not automatically a neutral market signal.[^obv-to-ma20-ratio-c2d23566c19a630d]
- The denominator is the mean of signed cumulative OBV, not its mean absolute value. A ratio above 1 alone does not establish positive OBV or accumulation.[^obv-to-ma20-ratio-c2d23566c19a630d]
- Distinguish cumulative OBV slope, its ratio to a moving average, and normalized change. Cumulative history and denominator choice affect interpretation.[^obv-to-ma20-ratio-c2d23566c19a630d]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^obv-to-ma20-ratio-c2d23566c19a630d]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^obv-to-ma20-ratio-c2d23566c19a630d]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^obv-to-ma20-ratio-c2d23566c19a630d]

- [OBV Change 5D Normalized](obv-change-5d-normalized.md) — source-listed peer.[^obv-to-ma20-ratio-c2d23566c19a630d]
- [On Balance Volume Increasing](on-balance-volume-increasing.md) — source-listed peer.[^obv-to-ma20-ratio-c2d23566c19a630d]
- [On Balance Volume Decreasing](on-balance-volume-decreasing.md) — source-listed peer.[^obv-to-ma20-ratio-c2d23566c19a630d]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^obv-to-ma20-ratio-c2d23566c19a630d]: [OBV to MA20 Ratio — source card](../sources/obv-to-ma20-ratio-c2d23566c19a630d.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

