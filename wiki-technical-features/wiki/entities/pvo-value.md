---
type: entity
title: PVO Value
description: Definition, scale, history, lag, interpretation, and source-listed peers for PVO Value.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: pvo-value-3218f48141fc55fa
  resource: ../sources/pvo-value-3218f48141fc55fa.md
  title: PVO Value — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: PVO Value
family: Percentage Volume Oscillator
semantic_contract:
  meaning: 100*(EMA12(Volume)-EMA26(Volume))/EMA26(Volume)
  unit_scale: percentage points (2 means 2%)
  lookback_sessions: 12/26/9 EMA; change adds 5 rows; recursive history
  publication_lag_sessions: 0
---

# PVO Value

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `PVO Value`. Family: [Percentage Volume Oscillator](../concepts/percentage-volume-oscillator.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^pvo-value-3218f48141fc55fa]

100*(EMA12(Volume)-EMA26(Volume))/EMA26(Volume)[^technical-feature-catalog-v1-1d2320657b931c88][^pvo-value-3218f48141fc55fa]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | percentage points (2 means 2%)[^technical-feature-catalog-v1-1d2320657b931c88][^pvo-value-3218f48141fc55fa] |
| History / parameters | 12/26/9 EMA; change adds 5 rows; recursive history[^technical-feature-catalog-v1-1d2320657b931c88][^pvo-value-3218f48141fc55fa] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^pvo-value-3218f48141fc55fa] |

## Interpretation and limitations

- Read 2 as 2%, not 200%. Changes and histogram differences remain in percentage-point units.[^pvo-value-3218f48141fc55fa]
- PVO compares volume EMAs. Its sign describes their volume relationship and does not by itself establish price direction.[^pvo-value-3218f48141fc55fa]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^pvo-value-3218f48141fc55fa]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^pvo-value-3218f48141fc55fa]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^pvo-value-3218f48141fc55fa]

- [Volume](volume.md) — source-listed peer.[^pvo-value-3218f48141fc55fa]
- [PVO Signal](pvo-signal.md) — source-listed peer.[^pvo-value-3218f48141fc55fa]
- [PVO Histogram](pvo-histogram.md) — source-listed peer.[^pvo-value-3218f48141fc55fa]
- [PVO Positive](pvo-positive.md) — source-listed peer.[^pvo-value-3218f48141fc55fa]

### Explicitly named formula inputs

- [Volume](volume.md) — named in the definition.[^pvo-value-3218f48141fc55fa]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^pvo-value-3218f48141fc55fa]: [PVO Value — source card](../sources/pvo-value-3218f48141fc55fa.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

