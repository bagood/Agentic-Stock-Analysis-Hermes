---
type: entity
title: Foreign Net Flow ZScore 10D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Foreign Net Flow ZScore 10D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: foreign-net-flow-zscore-10d-f90991fc97bd29e7
  resource: ../sources/foreign-net-flow-zscore-10d-f90991fc97bd29e7.md
  title: Foreign Net Flow ZScore 10D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Foreign Net Flow ZScore 10D
family: Foreign flow
semantic_contract:
  meaning: zscore(Foreign Buy - Foreign Sell,10)
  unit_scale: standard deviations
  lookback_sessions: 10 trading observation(s)
  publication_lag_sessions: 1
---

# Foreign Net Flow ZScore 10D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Foreign Net Flow ZScore 10D`. Family: [Foreign flow](../concepts/foreign-flow.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-flow-zscore-10d-f90991fc97bd29e7]

zscore(Foreign Buy - Foreign Sell,10)[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-flow-zscore-10d-f90991fc97bd29e7]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | standard deviations[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-flow-zscore-10d-f90991fc97bd29e7] |
| History / parameters | 10 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-flow-zscore-10d-f90991fc97bd29e7] |
| Publication lag (sessions) | 1[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-flow-zscore-10d-f90991fc97bd29e7] |

## Interpretation and limitations

- Interpret the value in standardized units, not percentages. zscore uses rolling population standard deviation (ddof=0); a zero denominator produces null.[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]

- [Foreign Net Flow ZScore 60D](foreign-net-flow-zscore-60d.md) — source-listed peer.[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]
- [Foreign Net Flow ZScore 20D](foreign-net-flow-zscore-20d.md) — source-listed peer.[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]
- [Foreign Net Flow ZScore 5D](foreign-net-flow-zscore-5d.md) — source-listed peer.[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]
- [Foreign Net Flow Signed Log](foreign-net-flow-signed-log.md) — source-listed peer.[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]

### Explicitly named formula inputs

- `Foreign Buy` — named auxiliary input; no standalone catalog field contract or CSV-column guarantee is supplied.[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]
- `Foreign Sell` — named auxiliary input; no standalone catalog field contract or CSV-column guarantee is supplied.[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^foreign-net-flow-zscore-10d-f90991fc97bd29e7]: [Foreign Net Flow ZScore 10D — source card](../sources/foreign-net-flow-zscore-10d-f90991fc97bd29e7.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

