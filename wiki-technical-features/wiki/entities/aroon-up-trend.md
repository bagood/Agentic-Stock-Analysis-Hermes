---
type: entity
title: Aroon Up Trend
description: Definition, scale, history, lag, interpretation, and source-listed peers for Aroon Up Trend.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: aroon-up-trend-88b10dcb5870cc43
  resource: ../sources/aroon-up-trend-88b10dcb5870cc43.md
  title: Aroon Up Trend — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Aroon Up Trend
family: Aroon
semantic_contract:
  meaning: 1 when Aroon Up >= 70; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: 25 trading observation(s)
  publication_lag_sessions: 0
---

# Aroon Up Trend

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Aroon Up Trend`. Family: [Aroon](../concepts/aroon.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^aroon-up-trend-88b10dcb5870cc43]

1 when Aroon Up >= 70; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^aroon-up-trend-88b10dcb5870cc43]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^aroon-up-trend-88b10dcb5870cc43] |
| History / parameters | 25 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^aroon-up-trend-88b10dcb5870cc43] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^aroon-up-trend-88b10dcb5870cc43] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^aroon-up-trend-88b10dcb5870cc43]
- Use Up and Down for the two recency measures; use the oscillator for their difference. A position-change flag alone does not identify the new direction.[^aroon-up-trend-88b10dcb5870cc43]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^aroon-up-trend-88b10dcb5870cc43]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^aroon-up-trend-88b10dcb5870cc43]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^aroon-up-trend-88b10dcb5870cc43]

- [Aroon Up](aroon-up.md) — source-listed peer.[^aroon-up-trend-88b10dcb5870cc43]
- [Aroon Down Trend](aroon-down-trend.md) — source-listed peer.[^aroon-up-trend-88b10dcb5870cc43]
- [Aroon Change Position](aroon-change-position.md) — source-listed peer.[^aroon-up-trend-88b10dcb5870cc43]
- [Aroon Down](aroon-down.md) — source-listed peer.[^aroon-up-trend-88b10dcb5870cc43]

### Explicitly named formula inputs

- [Aroon Up](aroon-up.md) — named in the definition.[^aroon-up-trend-88b10dcb5870cc43]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^aroon-up-trend-88b10dcb5870cc43]: [Aroon Up Trend — source card](../sources/aroon-up-trend-88b10dcb5870cc43.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

