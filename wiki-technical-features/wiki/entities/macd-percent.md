---
type: entity
title: MACD Percent
description: Definition, scale, history, lag, interpretation, and source-listed peers for MACD Percent.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: macd-percent-b68c9557a599c629
  resource: ../sources/macd-percent-b68c9557a599c629.md
  title: MACD Percent — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: MACD Percent
family: MACD
semantic_contract:
  meaning: (EMA12 - EMA26) / EMA26
  unit_scale: decimal ratio
  lookback_sessions: 12/26/9 EMA; change adds 5-row difference; recursive history
  publication_lag_sessions: 0
---

# MACD Percent

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `MACD Percent`. Family: [MACD](../concepts/macd.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^macd-percent-b68c9557a599c629]

(EMA12 - EMA26) / EMA26[^technical-feature-catalog-v1-1d2320657b931c88][^macd-percent-b68c9557a599c629]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^macd-percent-b68c9557a599c629] |
| History / parameters | 12/26/9 EMA; change adds 5-row difference; recursive history[^technical-feature-catalog-v1-1d2320657b931c88][^macd-percent-b68c9557a599c629] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^macd-percent-b68c9557a599c629] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^macd-percent-b68c9557a599c629]
- Distinguish MACD level, signal, histogram, and histogram change. The Near 0 flags use an adaptive raw-histogram threshold, not a fixed threshold on the normalized Percent fields.[^macd-percent-b68c9557a599c629]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^macd-percent-b68c9557a599c629]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^macd-percent-b68c9557a599c629]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^macd-percent-b68c9557a599c629]

- [MACD Signal Percent](macd-signal-percent.md) — source-listed peer.[^macd-percent-b68c9557a599c629]
- [MACD Histogram Percent](macd-histogram-percent.md) — source-listed peer.[^macd-percent-b68c9557a599c629]
- [MACD Non-Near 0 Positive](macd-non-near-0-positive.md) — source-listed peer.[^macd-percent-b68c9557a599c629]
- [MACD Histogram Change 5D](macd-histogram-change-5d.md) — source-listed peer.[^macd-percent-b68c9557a599c629]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^macd-percent-b68c9557a599c629]: [MACD Percent — source card](../sources/macd-percent-b68c9557a599c629.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

