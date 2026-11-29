---
type: entity
title: Foreign Participation 1D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Foreign Participation 1D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: foreign-participation-1d-4be87d5fb32639d8
  resource: ../sources/foreign-participation-1d-4be87d5fb32639d8.md
  title: Foreign Participation 1D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Foreign Participation 1D
family: Foreign flow
semantic_contract:
  meaning: sum(Foreign Buy + Foreign Sell) / (2*sum(Volume)) over 1 observations
  unit_scale: decimal ratio
  lookback_sessions: 1 trading observation(s)
  publication_lag_sessions: 1
---

# Foreign Participation 1D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Foreign Participation 1D`. Family: [Foreign flow](../concepts/foreign-flow.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-participation-1d-4be87d5fb32639d8]

sum(Foreign Buy + Foreign Sell) / (2*sum(Volume)) over 1 observations[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-participation-1d-4be87d5fb32639d8]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-participation-1d-4be87d5fb32639d8] |
| History / parameters | 1 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-participation-1d-4be87d5fb32639d8] |
| Publication lag (sessions) | 1[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-participation-1d-4be87d5fb32639d8] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^foreign-participation-1d-4be87d5fb32639d8]
- The denominator includes a factor of 2. Do not interpret this as the unhalved sum of buy share and sell share.[^foreign-participation-1d-4be87d5fb32639d8]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-participation-1d-4be87d5fb32639d8]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-participation-1d-4be87d5fb32639d8]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^foreign-participation-1d-4be87d5fb32639d8]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^foreign-participation-1d-4be87d5fb32639d8]

- [Volume](volume.md) — source-listed peer.[^foreign-participation-1d-4be87d5fb32639d8]
- [Foreign Participation 20D](foreign-participation-20d.md) — source-listed peer.[^foreign-participation-1d-4be87d5fb32639d8]
- [Foreign Participation 5D](foreign-participation-5d.md) — source-listed peer.[^foreign-participation-1d-4be87d5fb32639d8]
- [Foreign Participation 60D](foreign-participation-60d.md) — source-listed peer.[^foreign-participation-1d-4be87d5fb32639d8]

### Explicitly named formula inputs

- `Foreign Buy` — named auxiliary input; no standalone catalog field contract or CSV-column guarantee is supplied.[^foreign-participation-1d-4be87d5fb32639d8]
- `Foreign Sell` — named auxiliary input; no standalone catalog field contract or CSV-column guarantee is supplied.[^foreign-participation-1d-4be87d5fb32639d8]
- [Volume](volume.md) — named in the definition.[^foreign-participation-1d-4be87d5fb32639d8]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^foreign-participation-1d-4be87d5fb32639d8]: [Foreign Participation 1D — source card](../sources/foreign-participation-1d-4be87d5fb32639d8.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

