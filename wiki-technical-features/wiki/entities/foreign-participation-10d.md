---
type: entity
title: Foreign Participation 10D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Foreign Participation 10D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: foreign-participation-10d-9e6700cd4cc75440
  resource: ../sources/foreign-participation-10d-9e6700cd4cc75440.md
  title: Foreign Participation 10D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Foreign Participation 10D
family: Foreign flow
semantic_contract:
  meaning: sum(Foreign Buy + Foreign Sell) / (2*sum(Volume)) over 10 observations
  unit_scale: decimal ratio
  lookback_sessions: 10 trading observation(s)
  publication_lag_sessions: 1
---

# Foreign Participation 10D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Foreign Participation 10D`. Family: [Foreign flow](../concepts/foreign-flow.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-participation-10d-9e6700cd4cc75440]

sum(Foreign Buy + Foreign Sell) / (2*sum(Volume)) over 10 observations[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-participation-10d-9e6700cd4cc75440]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-participation-10d-9e6700cd4cc75440] |
| History / parameters | 10 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-participation-10d-9e6700cd4cc75440] |
| Publication lag (sessions) | 1[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-participation-10d-9e6700cd4cc75440] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^foreign-participation-10d-9e6700cd4cc75440]
- The denominator includes a factor of 2. Do not interpret this as the unhalved sum of buy share and sell share.[^foreign-participation-10d-9e6700cd4cc75440]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-participation-10d-9e6700cd4cc75440]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-participation-10d-9e6700cd4cc75440]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^foreign-participation-10d-9e6700cd4cc75440]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^foreign-participation-10d-9e6700cd4cc75440]

- [Volume](volume.md) — source-listed peer.[^foreign-participation-10d-9e6700cd4cc75440]
- [Foreign Participation 20D](foreign-participation-20d.md) — source-listed peer.[^foreign-participation-10d-9e6700cd4cc75440]
- [Foreign Participation 5D](foreign-participation-5d.md) — source-listed peer.[^foreign-participation-10d-9e6700cd4cc75440]
- [Foreign Participation 1D](foreign-participation-1d.md) — source-listed peer.[^foreign-participation-10d-9e6700cd4cc75440]

### Explicitly named formula inputs

- `Foreign Buy` — named auxiliary input; no standalone catalog field contract or CSV-column guarantee is supplied.[^foreign-participation-10d-9e6700cd4cc75440]
- `Foreign Sell` — named auxiliary input; no standalone catalog field contract or CSV-column guarantee is supplied.[^foreign-participation-10d-9e6700cd4cc75440]
- [Volume](volume.md) — named in the definition.[^foreign-participation-10d-9e6700cd4cc75440]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^foreign-participation-10d-9e6700cd4cc75440]: [Foreign Participation 10D — source card](../sources/foreign-participation-10d-9e6700cd4cc75440.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

