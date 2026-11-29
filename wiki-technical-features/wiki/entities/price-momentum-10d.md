---
type: entity
title: Price Momentum 10D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Price Momentum 10D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: price-momentum-10d-e310f00de7c4c61d
  resource: ../sources/price-momentum-10d-e310f00de7c4c61d.md
  title: Price Momentum 10D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Price Momentum 10D
family: Price returns and momentum
semantic_contract:
  meaning: Close(t)/Close(t-10) - 1
  unit_scale: decimal return
  lookback_sessions: 10-row difference
  publication_lag_sessions: 0
---

# Price Momentum 10D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Price Momentum 10D`. Family: [Price returns and momentum](../concepts/price-returns-and-momentum.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^price-momentum-10d-e310f00de7c4c61d]

Close(t)/Close(t-10) - 1[^technical-feature-catalog-v1-1d2320657b931c88][^price-momentum-10d-e310f00de7c4c61d]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal return[^technical-feature-catalog-v1-1d2320657b931c88][^price-momentum-10d-e310f00de7c4c61d] |
| History / parameters | 10-row difference[^technical-feature-catalog-v1-1d2320657b931c88][^price-momentum-10d-e310f00de7c4c61d] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^price-momentum-10d-e310f00de7c4c61d] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^price-momentum-10d-e310f00de7c4c61d]
- Keep historical returns, opening gaps, intraday moves, and close location separate. A historical lookback does not define a future forecast horizon.[^price-momentum-10d-e310f00de7c4c61d]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^price-momentum-10d-e310f00de7c4c61d]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^price-momentum-10d-e310f00de7c4c61d]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^price-momentum-10d-e310f00de7c4c61d]

- [Price Momentum 20D](price-momentum-20d.md) — source-listed peer.[^price-momentum-10d-e310f00de7c4c61d]
- [Price Momentum 5D](price-momentum-5d.md) — source-listed peer.[^price-momentum-10d-e310f00de7c4c61d]
- [Log Return 10D](log-return-10d.md) — source-listed peer.[^price-momentum-10d-e310f00de7c4c61d]
- [Log Return 3D](log-return-3d.md) — source-listed peer.[^price-momentum-10d-e310f00de7c4c61d]

### Explicitly named formula inputs

- [Close](close.md) — named in the definition.[^price-momentum-10d-e310f00de7c4c61d]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^price-momentum-10d-e310f00de7c4c61d]: [Price Momentum 10D — source card](../sources/price-momentum-10d-e310f00de7c4c61d.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

