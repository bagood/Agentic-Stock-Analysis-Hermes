---
type: entity
title: Fisher Transform Trigger
description: Definition, scale, history, lag, interpretation, and source-listed peers for Fisher Transform Trigger.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: fisher-transform-trigger-a78ad92c576aeeb1
  resource: ../sources/fisher-transform-trigger-a78ad92c576aeeb1.md
  title: Fisher Transform Trigger — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Fisher Transform Trigger
family: Fisher transform
semantic_contract:
  meaning: Previous Fisher value
  unit_scale: dimensionless transform units
  lookback_sessions: 10; recursive smoothing; trigger adds 1 and change adds 5 rows
  publication_lag_sessions: 0
---

# Fisher Transform Trigger

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Fisher Transform Trigger`. Family: [Fisher transform](../concepts/fisher-transform.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^fisher-transform-trigger-a78ad92c576aeeb1]

Previous Fisher value[^technical-feature-catalog-v1-1d2320657b931c88][^fisher-transform-trigger-a78ad92c576aeeb1]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | dimensionless transform units[^technical-feature-catalog-v1-1d2320657b931c88][^fisher-transform-trigger-a78ad92c576aeeb1] |
| History / parameters | 10; recursive smoothing; trigger adds 1 and change adds 5 rows[^technical-feature-catalog-v1-1d2320657b931c88][^fisher-transform-trigger-a78ad92c576aeeb1] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^fisher-transform-trigger-a78ad92c576aeeb1] |

## Interpretation and limitations

- Distinguish the transform, previous-value trigger, spread, and change. A reversal flag identifies a comparison change without specifying the new direction.[^fisher-transform-trigger-a78ad92c576aeeb1]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^fisher-transform-trigger-a78ad92c576aeeb1]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^fisher-transform-trigger-a78ad92c576aeeb1]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^fisher-transform-trigger-a78ad92c576aeeb1]

- [Fisher Transform](fisher-transform.md) — source-listed peer.[^fisher-transform-trigger-a78ad92c576aeeb1]
- [Fisher Change 5D](fisher-change-5d.md) — source-listed peer.[^fisher-transform-trigger-a78ad92c576aeeb1]
- [Fisher Spread](fisher-spread.md) — source-listed peer.[^fisher-transform-trigger-a78ad92c576aeeb1]
- [Fisher Up trend](fisher-up-trend.md) — source-listed peer.[^fisher-transform-trigger-a78ad92c576aeeb1]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^fisher-transform-trigger-a78ad92c576aeeb1]: [Fisher Transform Trigger — source card](../sources/fisher-transform-trigger-a78ad92c576aeeb1.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

