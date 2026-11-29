---
type: entity
title: CMF Change 5D
description: Definition, scale, history, lag, interpretation, and source-listed peers for CMF Change 5D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: cmf-change-5d-2131fc05097f425b
  resource: ../sources/cmf-change-5d-2131fc05097f425b.md
  title: CMF Change 5D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: CMF Change 5D
family: Chaikin Money Flow
semantic_contract:
  meaning: CMF(t) - CMF(t-5)
  unit_scale: ratio difference
  lookback_sessions: 20 plus 5-row difference
  publication_lag_sessions: 0
---

# CMF Change 5D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `CMF Change 5D`. Family: [Chaikin Money Flow](../concepts/chaikin-money-flow.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^cmf-change-5d-2131fc05097f425b]

CMF(t) - CMF(t-5)[^technical-feature-catalog-v1-1d2320657b931c88][^cmf-change-5d-2131fc05097f425b]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | ratio difference[^technical-feature-catalog-v1-1d2320657b931c88][^cmf-change-5d-2131fc05097f425b] |
| History / parameters | 20 plus 5-row difference[^technical-feature-catalog-v1-1d2320657b931c88][^cmf-change-5d-2131fc05097f425b] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^cmf-change-5d-2131fc05097f425b] |

## Interpretation and limitations

- This is a difference between ratio-valued quantities, not their percentage rate of change. Preserve the stated ordering of the subtraction.[^cmf-change-5d-2131fc05097f425b]
- Distinguish CMF level, change, threshold flags, and zero-touch/crossover events. A crossover event alone does not specify its direction.[^cmf-change-5d-2131fc05097f425b]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^cmf-change-5d-2131fc05097f425b]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^cmf-change-5d-2131fc05097f425b]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^cmf-change-5d-2131fc05097f425b]

- [CMF Value](cmf-value.md) — source-listed peer.[^cmf-change-5d-2131fc05097f425b]
- [Strong Negative CMF](strong-negative-cmf.md) — source-listed peer.[^cmf-change-5d-2131fc05097f425b]
- [Strong Positive CMF](strong-positive-cmf.md) — source-listed peer.[^cmf-change-5d-2131fc05097f425b]
- [Negative CMF](negative-cmf.md) — source-listed peer.[^cmf-change-5d-2131fc05097f425b]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^cmf-change-5d-2131fc05097f425b]: [CMF Change 5D — source card](../sources/cmf-change-5d-2131fc05097f425b.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

