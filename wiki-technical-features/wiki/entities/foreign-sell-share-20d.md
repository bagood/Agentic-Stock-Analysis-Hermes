---
type: entity
title: Foreign Sell Share 20D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Foreign Sell Share 20D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: foreign-sell-share-20d-f7e25b3fdafd874a
  resource: ../sources/foreign-sell-share-20d-f7e25b3fdafd874a.md
  title: Foreign Sell Share 20D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Foreign Sell Share 20D
family: Foreign flow
semantic_contract:
  meaning: sum(Foreign Sell) / sum(Volume) over 20 observations
  unit_scale: decimal ratio
  lookback_sessions: 20 trading observation(s)
  publication_lag_sessions: 1
---

# Foreign Sell Share 20D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Foreign Sell Share 20D`. Family: [Foreign flow](../concepts/foreign-flow.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-sell-share-20d-f7e25b3fdafd874a]

sum(Foreign Sell) / sum(Volume) over 20 observations[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-sell-share-20d-f7e25b3fdafd874a]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-sell-share-20d-f7e25b3fdafd874a] |
| History / parameters | 20 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-sell-share-20d-f7e25b3fdafd874a] |
| Publication lag (sessions) | 1[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-sell-share-20d-f7e25b3fdafd874a] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^foreign-sell-share-20d-f7e25b3fdafd874a]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-sell-share-20d-f7e25b3fdafd874a]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-sell-share-20d-f7e25b3fdafd874a]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^foreign-sell-share-20d-f7e25b3fdafd874a]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^foreign-sell-share-20d-f7e25b3fdafd874a]

- [Volume](volume.md) — source-listed peer.[^foreign-sell-share-20d-f7e25b3fdafd874a]
- [Foreign Sell Share 10D](foreign-sell-share-10d.md) — source-listed peer.[^foreign-sell-share-20d-f7e25b3fdafd874a]
- [Foreign Sell Share 60D](foreign-sell-share-60d.md) — source-listed peer.[^foreign-sell-share-20d-f7e25b3fdafd874a]
- [Foreign Sell Share 1D](foreign-sell-share-1d.md) — source-listed peer.[^foreign-sell-share-20d-f7e25b3fdafd874a]

### Explicitly named formula inputs

- `Foreign Sell` — named auxiliary input; no standalone catalog field contract or CSV-column guarantee is supplied.[^foreign-sell-share-20d-f7e25b3fdafd874a]
- [Volume](volume.md) — named in the definition.[^foreign-sell-share-20d-f7e25b3fdafd874a]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^foreign-sell-share-20d-f7e25b3fdafd874a]: [Foreign Sell Share 20D — source card](../sources/foreign-sell-share-20d-f7e25b3fdafd874a.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

