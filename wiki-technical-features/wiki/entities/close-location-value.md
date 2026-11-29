---
type: entity
title: Close Location Value
description: Definition, scale, history, lag, interpretation, and source-listed peers for Close Location Value.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: close-location-value-e7f6b49996fe0329
  resource: ../sources/close-location-value-e7f6b49996fe0329.md
  title: Close Location Value — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Close Location Value
family: Price returns and momentum
semantic_contract:
  meaning: (2*Close-Low-High)/(High-Low)
  unit_scale: dimensionless; usually -1..1
  lookback_sessions: 1 trading observation(s)
  publication_lag_sessions: 0
---

# Close Location Value

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Close Location Value`. Family: [Price returns and momentum](../concepts/price-returns-and-momentum.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^close-location-value-e7f6b49996fe0329]

(2*Close-Low-High)/(High-Low)[^technical-feature-catalog-v1-1d2320657b931c88][^close-location-value-e7f6b49996fe0329]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | dimensionless; usually -1..1[^technical-feature-catalog-v1-1d2320657b931c88][^close-location-value-e7f6b49996fe0329] |
| History / parameters | 1 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^close-location-value-e7f6b49996fe0329] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^close-location-value-e7f6b49996fe0329] |

## Interpretation and limitations

- With a nonzero session range, +1 places Close at High, -1 at Low, and 0 at the midpoint. A zero range leaves the denominator unavailable.[^close-location-value-e7f6b49996fe0329]
- Keep historical returns, opening gaps, intraday moves, and close location separate. A historical lookback does not define a future forecast horizon.[^close-location-value-e7f6b49996fe0329]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^close-location-value-e7f6b49996fe0329]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^close-location-value-e7f6b49996fe0329]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^close-location-value-e7f6b49996fe0329]

- [Log Return 10D](log-return-10d.md) — source-listed peer.[^close-location-value-e7f6b49996fe0329]
- [Price Momentum 20D](price-momentum-20d.md) — source-listed peer.[^close-location-value-e7f6b49996fe0329]
- [Log Return 3D](log-return-3d.md) — source-listed peer.[^close-location-value-e7f6b49996fe0329]
- [High Low Range Percent](high-low-range-percent.md) — source-listed peer.[^close-location-value-e7f6b49996fe0329]

### Explicitly named formula inputs

- [Close](close.md) — named in the definition.[^close-location-value-e7f6b49996fe0329]
- [Low](low.md) — named in the definition.[^close-location-value-e7f6b49996fe0329]
- [High](high.md) — named in the definition.[^close-location-value-e7f6b49996fe0329]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^close-location-value-e7f6b49996fe0329]: [Close Location Value — source card](../sources/close-location-value-e7f6b49996fe0329.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

