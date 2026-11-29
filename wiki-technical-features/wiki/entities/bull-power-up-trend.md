---
type: entity
title: Bull Power Up Trend
description: Definition, scale, history, lag, interpretation, and source-listed peers for Bull Power Up Trend.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: bull-power-up-trend-7ce3628187c9ce86
  resource: ../sources/bull-power-up-trend-7ce3628187c9ce86.md
  title: Bull Power Up Trend — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Bull Power Up Trend
family: Elder Ray bull and bear power
semantic_contract:
  meaning: 1 when normalized least-squares slope of previous 10 Bull Power observations > 0; 0 otherwise. Generator comparisons
    can yield 0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: EMA(13) plus prior 10-row slope
  publication_lag_sessions: 0
---

# Bull Power Up Trend

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Bull Power Up Trend`. Family: [Elder Ray bull and bear power](../concepts/elder-ray-bull-and-bear-power.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^bull-power-up-trend-7ce3628187c9ce86]

1 when normalized least-squares slope of previous 10 Bull Power observations > 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^bull-power-up-trend-7ce3628187c9ce86]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^bull-power-up-trend-7ce3628187c9ce86] |
| History / parameters | EMA(13) plus prior 10-row slope[^technical-feature-catalog-v1-1d2320657b931c88][^bull-power-up-trend-7ce3628187c9ce86] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^bull-power-up-trend-7ce3628187c9ce86] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^bull-power-up-trend-7ce3628187c9ce86]
- Distinguish power levels, prior-observation slopes, and the share of positive or negative observations. These describe different aspects of the same underlying series.[^bull-power-up-trend-7ce3628187c9ce86]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^bull-power-up-trend-7ce3628187c9ce86]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^bull-power-up-trend-7ce3628187c9ce86]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^bull-power-up-trend-7ce3628187c9ce86]

- [Bull Power Percent](bull-power-percent.md) — source-listed peer.[^bull-power-up-trend-7ce3628187c9ce86]
- [Bull Power 80% Positives](bull-power-80-percent-positives.md) — source-listed peer.[^bull-power-up-trend-7ce3628187c9ce86]
- [Bear Power Trend](bear-power-trend.md) — source-listed peer.[^bull-power-up-trend-7ce3628187c9ce86]
- [Bear Power 80% Negatives](bear-power-80-percent-negatives.md) — source-listed peer.[^bull-power-up-trend-7ce3628187c9ce86]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^bull-power-up-trend-7ce3628187c9ce86]: [Bull Power Up Trend — source card](../sources/bull-power-up-trend-7ce3628187c9ce86.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

