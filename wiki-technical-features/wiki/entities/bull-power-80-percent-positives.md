---
type: entity
title: Bull Power 80% Positives
description: Definition, scale, history, lag, interpretation, and source-listed peers for Bull Power 80% Positives.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: bull-power-80-percent-positives-7ac31a2a580830e5
  resource: ../sources/bull-power-80-percent-positives-7ac31a2a580830e5.md
  title: Bull Power 80% Positives — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Bull Power 80% Positives
family: Elder Ray bull and bear power
semantic_contract:
  meaning: 1 when at least 8 of previous 10 Bull Power observations are > 0; 0 otherwise. Generator comparisons can yield
    0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: EMA(13) plus prior 10 rows
  publication_lag_sessions: 0
---

# Bull Power 80% Positives

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Bull Power 80% Positives`. Family: [Elder Ray bull and bear power](../concepts/elder-ray-bull-and-bear-power.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^bull-power-80-percent-positives-7ac31a2a580830e5]

1 when at least 8 of previous 10 Bull Power observations are > 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^bull-power-80-percent-positives-7ac31a2a580830e5]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^bull-power-80-percent-positives-7ac31a2a580830e5] |
| History / parameters | EMA(13) plus prior 10 rows[^technical-feature-catalog-v1-1d2320657b931c88][^bull-power-80-percent-positives-7ac31a2a580830e5] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^bull-power-80-percent-positives-7ac31a2a580830e5] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^bull-power-80-percent-positives-7ac31a2a580830e5]
- Distinguish power levels, prior-observation slopes, and the share of positive or negative observations. These describe different aspects of the same underlying series.[^bull-power-80-percent-positives-7ac31a2a580830e5]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^bull-power-80-percent-positives-7ac31a2a580830e5]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^bull-power-80-percent-positives-7ac31a2a580830e5]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^bull-power-80-percent-positives-7ac31a2a580830e5]

- [Bear Power 80% Negatives](bear-power-80-percent-negatives.md) — source-listed peer.[^bull-power-80-percent-positives-7ac31a2a580830e5]
- [Bull Power Up Trend](bull-power-up-trend.md) — source-listed peer.[^bull-power-80-percent-positives-7ac31a2a580830e5]
- [Bull Power Percent](bull-power-percent.md) — source-listed peer.[^bull-power-80-percent-positives-7ac31a2a580830e5]
- [Bear Power Trend](bear-power-trend.md) — source-listed peer.[^bull-power-80-percent-positives-7ac31a2a580830e5]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^bull-power-80-percent-positives-7ac31a2a580830e5]: [Bull Power 80% Positives — source card](../sources/bull-power-80-percent-positives-7ac31a2a580830e5.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

