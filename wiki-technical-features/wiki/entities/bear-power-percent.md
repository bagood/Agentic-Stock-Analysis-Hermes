---
type: entity
title: Bear Power Percent
description: Definition, scale, history, lag, interpretation, and source-listed peers for Bear Power Percent.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: bear-power-percent-df8184ee34c80864
  resource: ../sources/bear-power-percent-df8184ee34c80864.md
  title: Bear Power Percent — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Bear Power Percent
family: Elder Ray bull and bear power
semantic_contract:
  meaning: (Low - EMA13) / Close
  unit_scale: decimal ratio
  lookback_sessions: EMA(13); recursive history
  publication_lag_sessions: 0
---

# Bear Power Percent

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Bear Power Percent`. Family: [Elder Ray bull and bear power](../concepts/elder-ray-bull-and-bear-power.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^bear-power-percent-df8184ee34c80864]

(Low - EMA13) / Close[^technical-feature-catalog-v1-1d2320657b931c88][^bear-power-percent-df8184ee34c80864]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^bear-power-percent-df8184ee34c80864] |
| History / parameters | EMA(13); recursive history[^technical-feature-catalog-v1-1d2320657b931c88][^bear-power-percent-df8184ee34c80864] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^bear-power-percent-df8184ee34c80864] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^bear-power-percent-df8184ee34c80864]
- Distinguish power levels, prior-observation slopes, and the share of positive or negative observations. These describe different aspects of the same underlying series.[^bear-power-percent-df8184ee34c80864]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^bear-power-percent-df8184ee34c80864]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^bear-power-percent-df8184ee34c80864]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^bear-power-percent-df8184ee34c80864]

- [Bear Power 80% Negatives](bear-power-80-percent-negatives.md) — source-listed peer.[^bear-power-percent-df8184ee34c80864]
- [Bear Power Trend](bear-power-trend.md) — source-listed peer.[^bear-power-percent-df8184ee34c80864]
- [Bull Power Percent](bull-power-percent.md) — source-listed peer.[^bear-power-percent-df8184ee34c80864]
- [Bull Power Up Trend](bull-power-up-trend.md) — source-listed peer.[^bear-power-percent-df8184ee34c80864]

### Explicitly named formula inputs

- [Low](low.md) — named in the definition.[^bear-power-percent-df8184ee34c80864]
- [Close](close.md) — named in the definition.[^bear-power-percent-df8184ee34c80864]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^bear-power-percent-df8184ee34c80864]: [Bear Power Percent — source card](../sources/bear-power-percent-df8184ee34c80864.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

