---
type: entity
title: Price Momentum 5D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Price Momentum 5D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: price-momentum-5d-9b4c376776d12300
  resource: ../sources/price-momentum-5d-9b4c376776d12300.md
  title: Price Momentum 5D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Price Momentum 5D
family: Price returns and momentum
semantic_contract:
  meaning: Close(t)/Close(t-5) - 1
  unit_scale: decimal return
  lookback_sessions: 5-row difference
  publication_lag_sessions: 0
---

# Price Momentum 5D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Price Momentum 5D`. Family: [Price returns and momentum](../concepts/price-returns-and-momentum.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^price-momentum-5d-9b4c376776d12300]

Close(t)/Close(t-5) - 1[^technical-feature-catalog-v1-1d2320657b931c88][^price-momentum-5d-9b4c376776d12300]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal return[^technical-feature-catalog-v1-1d2320657b931c88][^price-momentum-5d-9b4c376776d12300] |
| History / parameters | 5-row difference[^technical-feature-catalog-v1-1d2320657b931c88][^price-momentum-5d-9b4c376776d12300] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^price-momentum-5d-9b4c376776d12300] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^price-momentum-5d-9b4c376776d12300]
- Keep historical returns, opening gaps, intraday moves, and close location separate. A historical lookback does not define a future forecast horizon.[^price-momentum-5d-9b4c376776d12300]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^price-momentum-5d-9b4c376776d12300]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^price-momentum-5d-9b4c376776d12300]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^price-momentum-5d-9b4c376776d12300]

- [Price Momentum 20D](price-momentum-20d.md) — source-listed peer.[^price-momentum-5d-9b4c376776d12300]
- [Price Momentum 10D](price-momentum-10d.md) — source-listed peer.[^price-momentum-5d-9b4c376776d12300]
- [Log Return 5D](log-return-5d.md) — source-listed peer.[^price-momentum-5d-9b4c376776d12300]
- [Log Return 10D](log-return-10d.md) — source-listed peer.[^price-momentum-5d-9b4c376776d12300]

### Explicitly named formula inputs

- [Close](close.md) — named in the definition.[^price-momentum-5d-9b4c376776d12300]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^price-momentum-5d-9b4c376776d12300]: [Price Momentum 5D — source card](../sources/price-momentum-5d-9b4c376776d12300.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

