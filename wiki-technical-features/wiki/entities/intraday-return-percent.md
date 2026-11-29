---
type: entity
title: Intraday Return Percent
description: Definition, scale, history, lag, interpretation, and source-listed peers for Intraday Return Percent.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: intraday-return-percent-edb4a51db484843f
  resource: ../sources/intraday-return-percent-edb4a51db484843f.md
  title: Intraday Return Percent — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Intraday Return Percent
family: Price returns and momentum
semantic_contract:
  meaning: (Close-Open)/Open
  unit_scale: decimal ratio
  lookback_sessions: 1 trading observation(s)
  publication_lag_sessions: 0
---

# Intraday Return Percent

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Intraday Return Percent`. Family: [Price returns and momentum](../concepts/price-returns-and-momentum.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^intraday-return-percent-edb4a51db484843f]

(Close-Open)/Open[^technical-feature-catalog-v1-1d2320657b931c88][^intraday-return-percent-edb4a51db484843f]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^intraday-return-percent-edb4a51db484843f] |
| History / parameters | 1 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^intraday-return-percent-edb4a51db484843f] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^intraday-return-percent-edb4a51db484843f] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^intraday-return-percent-edb4a51db484843f]
- Keep historical returns, opening gaps, intraday moves, and close location separate. A historical lookback does not define a future forecast horizon.[^intraday-return-percent-edb4a51db484843f]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^intraday-return-percent-edb4a51db484843f]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^intraday-return-percent-edb4a51db484843f]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^intraday-return-percent-edb4a51db484843f]

- [Log Return 10D](log-return-10d.md) — source-listed peer.[^intraday-return-percent-edb4a51db484843f]
- [Log Return 3D](log-return-3d.md) — source-listed peer.[^intraday-return-percent-edb4a51db484843f]
- [Log Return 1D](log-return-1d.md) — source-listed peer.[^intraday-return-percent-edb4a51db484843f]
- [Log Return 5D](log-return-5d.md) — source-listed peer.[^intraday-return-percent-edb4a51db484843f]

### Explicitly named formula inputs

- [Close](close.md) — named in the definition.[^intraday-return-percent-edb4a51db484843f]
- [Open](open.md) — named in the definition.[^intraday-return-percent-edb4a51db484843f]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^intraday-return-percent-edb4a51db484843f]: [Intraday Return Percent — source card](../sources/intraday-return-percent-edb4a51db484843f.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

