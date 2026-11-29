---
type: entity
title: Bear Power 80% Negatives
description: Definition, scale, history, lag, interpretation, and source-listed peers for Bear Power 80% Negatives.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: bear-power-80-percent-negatives-ea02438151e0e5ea
  resource: ../sources/bear-power-80-percent-negatives-ea02438151e0e5ea.md
  title: Bear Power 80% Negatives — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Bear Power 80% Negatives
family: Elder Ray bull and bear power
semantic_contract:
  meaning: 1 when at least 8 of previous 10 Bear Power observations are < 0; 0 otherwise. Generator comparisons can yield
    0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: EMA(13) plus prior 10 rows
  publication_lag_sessions: 0
---

# Bear Power 80% Negatives

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Bear Power 80% Negatives`. Family: [Elder Ray bull and bear power](../concepts/elder-ray-bull-and-bear-power.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^bear-power-80-percent-negatives-ea02438151e0e5ea]

1 when at least 8 of previous 10 Bear Power observations are < 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^bear-power-80-percent-negatives-ea02438151e0e5ea]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^bear-power-80-percent-negatives-ea02438151e0e5ea] |
| History / parameters | EMA(13) plus prior 10 rows[^technical-feature-catalog-v1-1d2320657b931c88][^bear-power-80-percent-negatives-ea02438151e0e5ea] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^bear-power-80-percent-negatives-ea02438151e0e5ea] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^bear-power-80-percent-negatives-ea02438151e0e5ea]
- Distinguish power levels, prior-observation slopes, and the share of positive or negative observations. These describe different aspects of the same underlying series.[^bear-power-80-percent-negatives-ea02438151e0e5ea]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^bear-power-80-percent-negatives-ea02438151e0e5ea]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^bear-power-80-percent-negatives-ea02438151e0e5ea]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^bear-power-80-percent-negatives-ea02438151e0e5ea]

- [Bull Power 80% Positives](bull-power-80-percent-positives.md) — source-listed peer.[^bear-power-80-percent-negatives-ea02438151e0e5ea]
- [Bear Power Trend](bear-power-trend.md) — source-listed peer.[^bear-power-80-percent-negatives-ea02438151e0e5ea]
- [Bear Power Percent](bear-power-percent.md) — source-listed peer.[^bear-power-80-percent-negatives-ea02438151e0e5ea]
- [Bull Power Up Trend](bull-power-up-trend.md) — source-listed peer.[^bear-power-80-percent-negatives-ea02438151e0e5ea]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^bear-power-80-percent-negatives-ea02438151e0e5ea]: [Bear Power 80% Negatives — source card](../sources/bear-power-80-percent-negatives-ea02438151e0e5ea.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

