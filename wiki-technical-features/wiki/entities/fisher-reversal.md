---
type: entity
title: Fisher Reversal
description: Definition, scale, history, lag, interpretation, and source-listed peers for Fisher Reversal.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: fisher-reversal-aa0200a1bd94710b
  resource: ../sources/fisher-reversal-aa0200a1bd94710b.md
  title: Fisher Reversal — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Fisher Reversal
family: Fisher transform
semantic_contract:
  meaning: 1 when (Fisher >= trigger) differs from previous row; 0 otherwise. Generator comparisons can yield 0 during underlying
    warmup.
  unit_scale: binary 0/1
  lookback_sessions: 10 plus previous state
  publication_lag_sessions: 0
---

# Fisher Reversal

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Fisher Reversal`. Family: [Fisher transform](../concepts/fisher-transform.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^fisher-reversal-aa0200a1bd94710b]

1 when (Fisher >= trigger) differs from previous row; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^fisher-reversal-aa0200a1bd94710b]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^fisher-reversal-aa0200a1bd94710b] |
| History / parameters | 10 plus previous state[^technical-feature-catalog-v1-1d2320657b931c88][^fisher-reversal-aa0200a1bd94710b] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^fisher-reversal-aa0200a1bd94710b] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^fisher-reversal-aa0200a1bd94710b]
- Use the corresponding level or state features to identify the direction of the change.[^fisher-reversal-aa0200a1bd94710b]
- Distinguish the transform, previous-value trigger, spread, and change. A reversal flag identifies a comparison change without specifying the new direction.[^fisher-reversal-aa0200a1bd94710b]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^fisher-reversal-aa0200a1bd94710b]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^fisher-reversal-aa0200a1bd94710b]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^fisher-reversal-aa0200a1bd94710b]

- [Fisher Transform](fisher-transform.md) — source-listed peer.[^fisher-reversal-aa0200a1bd94710b]
- [Fisher Transform Trigger](fisher-transform-trigger.md) — source-listed peer.[^fisher-reversal-aa0200a1bd94710b]
- [Fisher Spread](fisher-spread.md) — source-listed peer.[^fisher-reversal-aa0200a1bd94710b]
- [Fisher Change 5D](fisher-change-5d.md) — source-listed peer.[^fisher-reversal-aa0200a1bd94710b]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^fisher-reversal-aa0200a1bd94710b]: [Fisher Reversal — source card](../sources/fisher-reversal-aa0200a1bd94710b.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

