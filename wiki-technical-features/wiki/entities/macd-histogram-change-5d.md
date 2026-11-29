---
type: entity
title: MACD Histogram Change 5D
description: Definition, scale, history, lag, interpretation, and source-listed peers for MACD Histogram Change 5D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: macd-histogram-change-5d-654cece602253071
  resource: ../sources/macd-histogram-change-5d-654cece602253071.md
  title: MACD Histogram Change 5D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: MACD Histogram Change 5D
family: MACD
semantic_contract:
  meaning: MACD Histogram Percent(t) - MACD Histogram Percent(t-5)
  unit_scale: decimal ratio
  lookback_sessions: 12/26/9 EMA; change adds 5-row difference; recursive history
  publication_lag_sessions: 0
---

# MACD Histogram Change 5D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `MACD Histogram Change 5D`. Family: [MACD](../concepts/macd.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^macd-histogram-change-5d-654cece602253071]

MACD Histogram Percent(t) - MACD Histogram Percent(t-5)[^technical-feature-catalog-v1-1d2320657b931c88][^macd-histogram-change-5d-654cece602253071]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^macd-histogram-change-5d-654cece602253071] |
| History / parameters | 12/26/9 EMA; change adds 5-row difference; recursive history[^technical-feature-catalog-v1-1d2320657b931c88][^macd-histogram-change-5d-654cece602253071] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^macd-histogram-change-5d-654cece602253071] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^macd-histogram-change-5d-654cece602253071]
- Distinguish MACD level, signal, histogram, and histogram change. The Near 0 flags use an adaptive raw-histogram threshold, not a fixed threshold on the normalized Percent fields.[^macd-histogram-change-5d-654cece602253071]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^macd-histogram-change-5d-654cece602253071]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^macd-histogram-change-5d-654cece602253071]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^macd-histogram-change-5d-654cece602253071]

- [MACD Histogram Percent](macd-histogram-percent.md) — source-listed peer.[^macd-histogram-change-5d-654cece602253071]
- [MACD Non-Near 0 Positive](macd-non-near-0-positive.md) — source-listed peer.[^macd-histogram-change-5d-654cece602253071]
- [MACD Percent](macd-percent.md) — source-listed peer.[^macd-histogram-change-5d-654cece602253071]
- [MACD Non-Near 0 Negative](macd-non-near-0-negative.md) — source-listed peer.[^macd-histogram-change-5d-654cece602253071]

### Explicitly named formula inputs

- [MACD Histogram Percent](macd-histogram-percent.md) — named in the definition.[^macd-histogram-change-5d-654cece602253071]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^macd-histogram-change-5d-654cece602253071]: [MACD Histogram Change 5D — source card](../sources/macd-histogram-change-5d-654cece602253071.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

