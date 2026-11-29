---
type: entity
title: Foreign Accumulation Day Share 20D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Foreign Accumulation Day Share 20D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: foreign-accumulation-day-share-20d-101c071ac5b98568
  resource: ../sources/foreign-accumulation-day-share-20d-101c071ac5b98568.md
  title: Foreign Accumulation Day Share 20D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Foreign Accumulation Day Share 20D
family: Foreign flow
semantic_contract:
  meaning: mean(1[Foreign Buy > Foreign Sell],20)
  unit_scale: fraction 0..1
  lookback_sessions: 20 trading observation(s)
  publication_lag_sessions: 1
---

# Foreign Accumulation Day Share 20D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Foreign Accumulation Day Share 20D`. Family: [Foreign flow](../concepts/foreign-flow.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-accumulation-day-share-20d-101c071ac5b98568]

mean(1[Foreign Buy > Foreign Sell],20)[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-accumulation-day-share-20d-101c071ac5b98568]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | fraction 0..1[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-accumulation-day-share-20d-101c071ac5b98568] |
| History / parameters | 20 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-accumulation-day-share-20d-101c071ac5b98568] |
| Publication lag (sessions) | 1[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-accumulation-day-share-20d-101c071ac5b98568] |

## Interpretation and limitations

- Read 0.60 as a 60% share. Keep the definition’s basis: a share of days and a share of volume are different measures.[^foreign-accumulation-day-share-20d-101c071ac5b98568]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-accumulation-day-share-20d-101c071ac5b98568]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-accumulation-day-share-20d-101c071ac5b98568]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^foreign-accumulation-day-share-20d-101c071ac5b98568]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^foreign-accumulation-day-share-20d-101c071ac5b98568]

- [Foreign Accumulation Day Share 60D](foreign-accumulation-day-share-60d.md) — source-listed peer.[^foreign-accumulation-day-share-20d-101c071ac5b98568]
- [Foreign Accumulation Day Share 10D](foreign-accumulation-day-share-10d.md) — source-listed peer.[^foreign-accumulation-day-share-20d-101c071ac5b98568]
- [Foreign Accumulation Day Share 5D](foreign-accumulation-day-share-5d.md) — source-listed peer.[^foreign-accumulation-day-share-20d-101c071ac5b98568]
- [Foreign Sell Share 20D](foreign-sell-share-20d.md) — source-listed peer.[^foreign-accumulation-day-share-20d-101c071ac5b98568]

### Explicitly named formula inputs

- `Foreign Buy` — named auxiliary input; no standalone catalog field contract or CSV-column guarantee is supplied.[^foreign-accumulation-day-share-20d-101c071ac5b98568]
- `Foreign Sell` — named auxiliary input; no standalone catalog field contract or CSV-column guarantee is supplied.[^foreign-accumulation-day-share-20d-101c071ac5b98568]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^foreign-accumulation-day-share-20d-101c071ac5b98568]: [Foreign Accumulation Day Share 20D — source card](../sources/foreign-accumulation-day-share-20d-101c071ac5b98568.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

