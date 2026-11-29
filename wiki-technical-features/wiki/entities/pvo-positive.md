---
type: entity
title: PVO Positive
description: Definition, scale, history, lag, interpretation, and source-listed peers for PVO Positive.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: pvo-positive-9b2ee89577247318
  resource: ../sources/pvo-positive-9b2ee89577247318.md
  title: PVO Positive — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: PVO Positive
family: Percentage Volume Oscillator
semantic_contract:
  meaning: 1 when PVO > 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: 12/26/9 EMA; recursive history
  publication_lag_sessions: 0
---

# PVO Positive

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `PVO Positive`. Family: [Percentage Volume Oscillator](../concepts/percentage-volume-oscillator.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^pvo-positive-9b2ee89577247318]

1 when PVO > 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^pvo-positive-9b2ee89577247318]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^pvo-positive-9b2ee89577247318] |
| History / parameters | 12/26/9 EMA; recursive history[^technical-feature-catalog-v1-1d2320657b931c88][^pvo-positive-9b2ee89577247318] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^pvo-positive-9b2ee89577247318] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^pvo-positive-9b2ee89577247318]
- PVO compares volume EMAs. Its sign describes their volume relationship and does not by itself establish price direction.[^pvo-positive-9b2ee89577247318]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^pvo-positive-9b2ee89577247318]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^pvo-positive-9b2ee89577247318]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^pvo-positive-9b2ee89577247318]

- [PVO Value](pvo-value.md) — source-listed peer.[^pvo-positive-9b2ee89577247318]
- [PVO Signal](pvo-signal.md) — source-listed peer.[^pvo-positive-9b2ee89577247318]
- [PVO Histogram](pvo-histogram.md) — source-listed peer.[^pvo-positive-9b2ee89577247318]
- [PVO Histogram Change 5D](pvo-histogram-change-5d.md) — source-listed peer.[^pvo-positive-9b2ee89577247318]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^pvo-positive-9b2ee89577247318]: [PVO Positive — source card](../sources/pvo-positive-9b2ee89577247318.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

