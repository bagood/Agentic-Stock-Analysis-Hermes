---
type: entity
title: Aroon Oscillator
description: Definition, scale, history, lag, interpretation, and source-listed peers for Aroon Oscillator.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: aroon-oscillator-7b0a19983f67c0d1
  resource: ../sources/aroon-oscillator-7b0a19983f67c0d1.md
  title: Aroon Oscillator — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Aroon Oscillator
family: Aroon
semantic_contract:
  meaning: Aroon Up - Aroon Down
  unit_scale: points; Up/Down 0..100, oscillator -100..100
  lookback_sessions: 25 trading observation(s)
  publication_lag_sessions: 0
---

# Aroon Oscillator

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Aroon Oscillator`. Family: [Aroon](../concepts/aroon.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^aroon-oscillator-7b0a19983f67c0d1]

Aroon Up - Aroon Down[^technical-feature-catalog-v1-1d2320657b931c88][^aroon-oscillator-7b0a19983f67c0d1]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | points; Up/Down 0..100, oscillator -100..100[^technical-feature-catalog-v1-1d2320657b931c88][^aroon-oscillator-7b0a19983f67c0d1] |
| History / parameters | 25 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^aroon-oscillator-7b0a19983f67c0d1] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^aroon-oscillator-7b0a19983f67c0d1] |

## Interpretation and limitations

- Use Up and Down for the two recency measures; use the oscillator for their difference. A position-change flag alone does not identify the new direction.[^aroon-oscillator-7b0a19983f67c0d1]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^aroon-oscillator-7b0a19983f67c0d1]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^aroon-oscillator-7b0a19983f67c0d1]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^aroon-oscillator-7b0a19983f67c0d1]

- [Aroon Up](aroon-up.md) — source-listed peer.[^aroon-oscillator-7b0a19983f67c0d1]
- [Aroon Down](aroon-down.md) — source-listed peer.[^aroon-oscillator-7b0a19983f67c0d1]
- [Aroon Change Position](aroon-change-position.md) — source-listed peer.[^aroon-oscillator-7b0a19983f67c0d1]
- [Aroon Down Trend](aroon-down-trend.md) — source-listed peer.[^aroon-oscillator-7b0a19983f67c0d1]

### Explicitly named formula inputs

- [Aroon Up](aroon-up.md) — named in the definition.[^aroon-oscillator-7b0a19983f67c0d1]
- [Aroon Down](aroon-down.md) — named in the definition.[^aroon-oscillator-7b0a19983f67c0d1]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^aroon-oscillator-7b0a19983f67c0d1]: [Aroon Oscillator — source card](../sources/aroon-oscillator-7b0a19983f67c0d1.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

