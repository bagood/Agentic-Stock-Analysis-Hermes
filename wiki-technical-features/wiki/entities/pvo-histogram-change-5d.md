---
type: entity
title: PVO Histogram Change 5D
description: Definition, scale, history, lag, interpretation, and source-listed peers for PVO Histogram Change 5D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: pvo-histogram-change-5d-cdec47ce27012f46
  resource: ../sources/pvo-histogram-change-5d-cdec47ce27012f46.md
  title: PVO Histogram Change 5D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: PVO Histogram Change 5D
family: Percentage Volume Oscillator
semantic_contract:
  meaning: Histogram(t) - Histogram(t-5)
  unit_scale: percentage points (2 means 2%)
  lookback_sessions: 12/26/9 EMA; change adds 5 rows; recursive history
  publication_lag_sessions: 0
---

# PVO Histogram Change 5D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `PVO Histogram Change 5D`. Family: [Percentage Volume Oscillator](../concepts/percentage-volume-oscillator.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^pvo-histogram-change-5d-cdec47ce27012f46]

Histogram(t) - Histogram(t-5)[^technical-feature-catalog-v1-1d2320657b931c88][^pvo-histogram-change-5d-cdec47ce27012f46]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | percentage points (2 means 2%)[^technical-feature-catalog-v1-1d2320657b931c88][^pvo-histogram-change-5d-cdec47ce27012f46] |
| History / parameters | 12/26/9 EMA; change adds 5 rows; recursive history[^technical-feature-catalog-v1-1d2320657b931c88][^pvo-histogram-change-5d-cdec47ce27012f46] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^pvo-histogram-change-5d-cdec47ce27012f46] |

## Interpretation and limitations

- Read 2 as 2%, not 200%. Changes and histogram differences remain in percentage-point units.[^pvo-histogram-change-5d-cdec47ce27012f46]
- PVO compares volume EMAs. Its sign describes their volume relationship and does not by itself establish price direction.[^pvo-histogram-change-5d-cdec47ce27012f46]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^pvo-histogram-change-5d-cdec47ce27012f46]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^pvo-histogram-change-5d-cdec47ce27012f46]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^pvo-histogram-change-5d-cdec47ce27012f46]

- [PVO Histogram](pvo-histogram.md) — source-listed peer.[^pvo-histogram-change-5d-cdec47ce27012f46]
- [PVO Signal](pvo-signal.md) — source-listed peer.[^pvo-histogram-change-5d-cdec47ce27012f46]
- [PVO Value](pvo-value.md) — source-listed peer.[^pvo-histogram-change-5d-cdec47ce27012f46]
- [PVO Positive](pvo-positive.md) — source-listed peer.[^pvo-histogram-change-5d-cdec47ce27012f46]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^pvo-histogram-change-5d-cdec47ce27012f46]: [PVO Histogram Change 5D — source card](../sources/pvo-histogram-change-5d-cdec47ce27012f46.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

