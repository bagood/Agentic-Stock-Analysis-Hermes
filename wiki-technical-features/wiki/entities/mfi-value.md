---
type: entity
title: MFI Value
description: Definition, scale, history, lag, interpretation, and source-listed peers for MFI Value.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: mfi-value-94604e5c071d7d82
  resource: ../sources/mfi-value-94604e5c071d7d82.md
  title: MFI Value — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: MFI Value
family: Money Flow Index
semantic_contract:
  meaning: Typical-price money-flow index
  unit_scale: points 0..100
  lookback_sessions: 14 trading observation(s)
  publication_lag_sessions: 0
---

# MFI Value

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `MFI Value`. Family: [Money Flow Index](../concepts/money-flow-index.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^mfi-value-94604e5c071d7d82]

Typical-price money-flow index[^technical-feature-catalog-v1-1d2320657b931c88][^mfi-value-94604e5c071d7d82]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | points 0..100[^technical-feature-catalog-v1-1d2320657b931c88][^mfi-value-94604e5c071d7d82] |
| History / parameters | 14 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^mfi-value-94604e5c071d7d82] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^mfi-value-94604e5c071d7d82] |

## Interpretation and limitations

- typical_price = (High + Low + Close) / 3. Preserve that price basis where it appears in the definition.[^mfi-value-94604e5c071d7d82]
- Distinguish MFI level, threshold flags, and slopes of prior observations. A threshold flag alone does not establish a subsequent reversal.[^mfi-value-94604e5c071d7d82]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^mfi-value-94604e5c071d7d82]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^mfi-value-94604e5c071d7d82]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^mfi-value-94604e5c071d7d82]

- [MFI Overbought](mfi-overbought.md) — source-listed peer.[^mfi-value-94604e5c071d7d82]
- [MFI Decreasing](mfi-decreasing.md) — source-listed peer.[^mfi-value-94604e5c071d7d82]
- [MFI Oversold](mfi-oversold.md) — source-listed peer.[^mfi-value-94604e5c071d7d82]
- [MFI Increasing](mfi-increasing.md) — source-listed peer.[^mfi-value-94604e5c071d7d82]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^mfi-value-94604e5c071d7d82]: [MFI Value — source card](../sources/mfi-value-94604e5c071d7d82.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

