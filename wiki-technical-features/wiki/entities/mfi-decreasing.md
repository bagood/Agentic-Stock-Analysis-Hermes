---
type: entity
title: MFI Decreasing
description: Definition, scale, history, lag, interpretation, and source-listed peers for MFI Decreasing.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: mfi-decreasing-1f7e6381508de511
  resource: ../sources/mfi-decreasing-1f7e6381508de511.md
  title: MFI Decreasing — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: MFI Decreasing
family: Money Flow Index
semantic_contract:
  meaning: 1 when normalized least-squares slope of previous 5 MFI observations < 0; 0 otherwise. Generator comparisons can
    yield 0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: MFI(14) plus prior 5-row slope
  publication_lag_sessions: 0
---

# MFI Decreasing

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `MFI Decreasing`. Family: [Money Flow Index](../concepts/money-flow-index.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^mfi-decreasing-1f7e6381508de511]

1 when normalized least-squares slope of previous 5 MFI observations < 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^mfi-decreasing-1f7e6381508de511]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^mfi-decreasing-1f7e6381508de511] |
| History / parameters | MFI(14) plus prior 5-row slope[^technical-feature-catalog-v1-1d2320657b931c88][^mfi-decreasing-1f7e6381508de511] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^mfi-decreasing-1f7e6381508de511] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^mfi-decreasing-1f7e6381508de511]
- Distinguish MFI level, threshold flags, and slopes of prior observations. A threshold flag alone does not establish a subsequent reversal.[^mfi-decreasing-1f7e6381508de511]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^mfi-decreasing-1f7e6381508de511]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^mfi-decreasing-1f7e6381508de511]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^mfi-decreasing-1f7e6381508de511]

- [MFI Overbought](mfi-overbought.md) — source-listed peer.[^mfi-decreasing-1f7e6381508de511]
- [MFI Oversold](mfi-oversold.md) — source-listed peer.[^mfi-decreasing-1f7e6381508de511]
- [MFI Increasing](mfi-increasing.md) — source-listed peer.[^mfi-decreasing-1f7e6381508de511]
- [MFI Value](mfi-value.md) — source-listed peer.[^mfi-decreasing-1f7e6381508de511]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^mfi-decreasing-1f7e6381508de511]: [MFI Decreasing — source card](../sources/mfi-decreasing-1f7e6381508de511.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

