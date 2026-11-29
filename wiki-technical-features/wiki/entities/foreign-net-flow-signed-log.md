---
type: entity
title: Foreign Net Flow Signed Log
description: Definition, scale, history, lag, interpretation, and source-listed peers for Foreign Net Flow Signed Log.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: foreign-net-flow-signed-log-1cfe36be9ec80d51
  resource: ../sources/foreign-net-flow-signed-log-1cfe36be9ec80d51.md
  title: Foreign Net Flow Signed Log — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Foreign Net Flow Signed Log
family: Foreign flow
semantic_contract:
  meaning: sign(net) * log(1+abs(net)), net=Foreign Buy-Foreign Sell
  unit_scale: signed natural-log volume
  lookback_sessions: 1 trading observation(s)
  publication_lag_sessions: 1
---

# Foreign Net Flow Signed Log

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Foreign Net Flow Signed Log`. Family: [Foreign flow](../concepts/foreign-flow.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-flow-signed-log-1cfe36be9ec80d51]

sign(net) * log(1+abs(net)), net=Foreign Buy-Foreign Sell[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-flow-signed-log-1cfe36be9ec80d51]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | signed natural-log volume[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-flow-signed-log-1cfe36be9ec80d51] |
| History / parameters | 1 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-flow-signed-log-1cfe36be9ec80d51] |
| Publication lag (sessions) | 1[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-flow-signed-log-1cfe36be9ec80d51] |

## Interpretation and limitations

- The sign follows net foreign flow; magnitude is log-compressed volume. It is not raw share count, IDR value, or a percentage.[^foreign-net-flow-signed-log-1cfe36be9ec80d51]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-net-flow-signed-log-1cfe36be9ec80d51]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-net-flow-signed-log-1cfe36be9ec80d51]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^foreign-net-flow-signed-log-1cfe36be9ec80d51]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^foreign-net-flow-signed-log-1cfe36be9ec80d51]

- [Foreign Net Flow ZScore 60D](foreign-net-flow-zscore-60d.md) — source-listed peer.[^foreign-net-flow-signed-log-1cfe36be9ec80d51]
- [Foreign Net Flow ZScore 10D](foreign-net-flow-zscore-10d.md) — source-listed peer.[^foreign-net-flow-signed-log-1cfe36be9ec80d51]
- [Foreign Net Flow ZScore 20D](foreign-net-flow-zscore-20d.md) — source-listed peer.[^foreign-net-flow-signed-log-1cfe36be9ec80d51]
- [Foreign Net Flow ZScore 5D](foreign-net-flow-zscore-5d.md) — source-listed peer.[^foreign-net-flow-signed-log-1cfe36be9ec80d51]

### Explicitly named formula inputs

- `Foreign Buy` — named auxiliary input; no standalone catalog field contract or CSV-column guarantee is supplied.[^foreign-net-flow-signed-log-1cfe36be9ec80d51]
- `Foreign Sell` — named auxiliary input; no standalone catalog field contract or CSV-column guarantee is supplied.[^foreign-net-flow-signed-log-1cfe36be9ec80d51]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^foreign-net-flow-signed-log-1cfe36be9ec80d51]: [Foreign Net Flow Signed Log — source card](../sources/foreign-net-flow-signed-log-1cfe36be9ec80d51.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

