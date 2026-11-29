---
type: entity
title: Vortex Positive Direction
description: Definition, scale, history, lag, interpretation, and source-listed peers for Vortex Positive Direction.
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
- id: vortex-positive-direction-60da1c252352935d
  resource: ../sources/vortex-positive-direction-60da1c252352935d.md
  title: Vortex Positive Direction — source card
feature_name: Vortex Positive Direction
family: Vortex
semantic_contract:
  meaning: 1 when Vortex Spread > 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: 14 trading observation(s)
  publication_lag_sessions: 0
---

# Vortex Positive Direction

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Vortex Positive Direction`. Family: [Vortex](../concepts/vortex.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-positive-direction-60da1c252352935d]

1 when Vortex Spread > 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-positive-direction-60da1c252352935d]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-positive-direction-60da1c252352935d] |
| History / parameters | 14 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-positive-direction-60da1c252352935d] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^vortex-positive-direction-60da1c252352935d] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^vortex-positive-direction-60da1c252352935d]
- Use Positive and Negative together; the spread states their difference. A direction flag gives the comparison result without its magnitude.[^vortex-positive-direction-60da1c252352935d]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^vortex-positive-direction-60da1c252352935d]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^vortex-positive-direction-60da1c252352935d]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^vortex-positive-direction-60da1c252352935d]

- [Vortex Spread](vortex-spread.md) — source-listed peer.[^vortex-positive-direction-60da1c252352935d]
- [Vortex Positive](vortex-positive.md) — source-listed peer.[^vortex-positive-direction-60da1c252352935d]
- [Vortex Negative](vortex-negative.md) — source-listed peer.[^vortex-positive-direction-60da1c252352935d]

### Explicitly named formula inputs

- [Vortex Spread](vortex-spread.md) — named in the definition.[^vortex-positive-direction-60da1c252352935d]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
[^vortex-positive-direction-60da1c252352935d]: [Vortex Positive Direction — source card](../sources/vortex-positive-direction-60da1c252352935d.md)
<!-- END GENERATED -->

## Human notes

