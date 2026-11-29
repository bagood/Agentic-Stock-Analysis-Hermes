---
type: entity
title: Vortex Spread
description: Definition, scale, history, lag, interpretation, and source-listed peers for Vortex Spread.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
- id: vortex-spread-72574ea13902d126
  resource: ../sources/vortex-spread-72574ea13902d126.md
  title: Vortex Spread — source card
feature_name: Vortex Spread
family: Vortex
semantic_contract:
  meaning: Vortex Positive - Vortex Negative
  unit_scale: ratio difference
  lookback_sessions: 14 trading observation(s)
  publication_lag_sessions: 0
---

# Vortex Spread

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Vortex Spread`. Family: [Vortex](../concepts/vortex.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-spread-72574ea13902d126]

Vortex Positive - Vortex Negative[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-spread-72574ea13902d126]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | ratio difference[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-spread-72574ea13902d126] |
| History / parameters | 14 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-spread-72574ea13902d126] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-spread-72574ea13902d126] |

## Interpretation and limitations

- This is a difference between ratio-valued quantities, not their percentage rate of change. Preserve the stated ordering of the subtraction.[^vortex-spread-72574ea13902d126]
- Use Positive and Negative together; the spread states their difference. A direction flag gives the comparison result without its magnitude.[^vortex-spread-72574ea13902d126]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^vortex-spread-72574ea13902d126]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^vortex-spread-72574ea13902d126]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^vortex-spread-72574ea13902d126]

- [Vortex Positive](vortex-positive.md) — source-listed peer.[^vortex-spread-72574ea13902d126]
- [Vortex Negative](vortex-negative.md) — source-listed peer.[^vortex-spread-72574ea13902d126]
- [Vortex Positive Direction](vortex-positive-direction.md) — source-listed peer.[^vortex-spread-72574ea13902d126]

### Explicitly named formula inputs

- [Vortex Positive](vortex-positive.md) — named in the definition.[^vortex-spread-72574ea13902d126]
- [Vortex Negative](vortex-negative.md) — named in the definition.[^vortex-spread-72574ea13902d126]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
[^vortex-spread-72574ea13902d126]: [Vortex Spread — source card](../sources/vortex-spread-72574ea13902d126.md)
<!-- END GENERATED -->

## Human notes

