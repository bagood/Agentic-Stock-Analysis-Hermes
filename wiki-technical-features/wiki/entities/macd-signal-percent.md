---
type: entity
title: MACD Signal Percent
description: Definition, scale, history, lag, interpretation, and source-listed peers for MACD Signal Percent.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: macd-signal-percent-b638939e3673f84a
  resource: ../sources/macd-signal-percent-b638939e3673f84a.md
  title: MACD Signal Percent — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: MACD Signal Percent
family: MACD
semantic_contract:
  meaning: EMA9 of raw MACD / EMA26
  unit_scale: decimal ratio
  lookback_sessions: 12/26/9 EMA; change adds 5-row difference; recursive history
  publication_lag_sessions: 0
---

# MACD Signal Percent

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `MACD Signal Percent`. Family: [MACD](../concepts/macd.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^macd-signal-percent-b638939e3673f84a]

EMA9 of raw MACD / EMA26[^technical-feature-catalog-v1-1d2320657b931c88][^macd-signal-percent-b638939e3673f84a]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^macd-signal-percent-b638939e3673f84a] |
| History / parameters | 12/26/9 EMA; change adds 5-row difference; recursive history[^technical-feature-catalog-v1-1d2320657b931c88][^macd-signal-percent-b638939e3673f84a] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^macd-signal-percent-b638939e3673f84a] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^macd-signal-percent-b638939e3673f84a]
- Distinguish MACD level, signal, histogram, and histogram change. The Near 0 flags use an adaptive raw-histogram threshold, not a fixed threshold on the normalized Percent fields.[^macd-signal-percent-b638939e3673f84a]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^macd-signal-percent-b638939e3673f84a]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^macd-signal-percent-b638939e3673f84a]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^macd-signal-percent-b638939e3673f84a]

- [MACD Percent](macd-percent.md) — source-listed peer.[^macd-signal-percent-b638939e3673f84a]
- [MACD Histogram Percent](macd-histogram-percent.md) — source-listed peer.[^macd-signal-percent-b638939e3673f84a]
- [MACD Non-Near 0 Positive](macd-non-near-0-positive.md) — source-listed peer.[^macd-signal-percent-b638939e3673f84a]
- [MACD Histogram Change 5D](macd-histogram-change-5d.md) — source-listed peer.[^macd-signal-percent-b638939e3673f84a]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^macd-signal-percent-b638939e3673f84a]: [MACD Signal Percent — source card](../sources/macd-signal-percent-b638939e3673f84a.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

