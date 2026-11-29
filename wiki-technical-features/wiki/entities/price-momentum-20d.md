---
type: entity
title: Price Momentum 20D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Price Momentum 20D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: price-momentum-20d-b6b17bf6b6b033cc
  resource: ../sources/price-momentum-20d-b6b17bf6b6b033cc.md
  title: Price Momentum 20D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Price Momentum 20D
family: Price returns and momentum
semantic_contract:
  meaning: Close(t)/Close(t-20) - 1
  unit_scale: decimal return
  lookback_sessions: 20-row difference
  publication_lag_sessions: 0
---

# Price Momentum 20D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Price Momentum 20D`. Family: [Price returns and momentum](../concepts/price-returns-and-momentum.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^price-momentum-20d-b6b17bf6b6b033cc]

Close(t)/Close(t-20) - 1[^technical-feature-catalog-v1-1d2320657b931c88][^price-momentum-20d-b6b17bf6b6b033cc]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal return[^technical-feature-catalog-v1-1d2320657b931c88][^price-momentum-20d-b6b17bf6b6b033cc] |
| History / parameters | 20-row difference[^technical-feature-catalog-v1-1d2320657b931c88][^price-momentum-20d-b6b17bf6b6b033cc] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^price-momentum-20d-b6b17bf6b6b033cc] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^price-momentum-20d-b6b17bf6b6b033cc]
- Keep historical returns, opening gaps, intraday moves, and close location separate. A historical lookback does not define a future forecast horizon.[^price-momentum-20d-b6b17bf6b6b033cc]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^price-momentum-20d-b6b17bf6b6b033cc]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^price-momentum-20d-b6b17bf6b6b033cc]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^price-momentum-20d-b6b17bf6b6b033cc]

- [Price Momentum 10D](price-momentum-10d.md) — source-listed peer.[^price-momentum-20d-b6b17bf6b6b033cc]
- [Price Momentum 5D](price-momentum-5d.md) — source-listed peer.[^price-momentum-20d-b6b17bf6b6b033cc]
- [Log Return 20D](log-return-20d.md) — source-listed peer.[^price-momentum-20d-b6b17bf6b6b033cc]
- [Log Return 10D](log-return-10d.md) — source-listed peer.[^price-momentum-20d-b6b17bf6b6b033cc]

### Explicitly named formula inputs

- [Close](close.md) — named in the definition.[^price-momentum-20d-b6b17bf6b6b033cc]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^price-momentum-20d-b6b17bf6b6b033cc]: [Price Momentum 20D — source card](../sources/price-momentum-20d-b6b17bf6b6b033cc.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

