---
type: entity
title: Log Return 1D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Log Return 1D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: log-return-1d-7cb66530802f3b1c
  resource: ../sources/log-return-1d-7cb66530802f3b1c.md
  title: Log Return 1D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Log Return 1D
family: Price returns and momentum
semantic_contract:
  meaning: log(Close(t)) - log(Close(t-1))
  unit_scale: natural-log return
  lookback_sessions: 1-row difference
  publication_lag_sessions: 0
---

# Log Return 1D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Log Return 1D`. Family: [Price returns and momentum](../concepts/price-returns-and-momentum.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^log-return-1d-7cb66530802f3b1c]

log(Close(t)) - log(Close(t-1))[^technical-feature-catalog-v1-1d2320657b931c88][^log-return-1d-7cb66530802f3b1c]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | natural-log return[^technical-feature-catalog-v1-1d2320657b931c88][^log-return-1d-7cb66530802f3b1c] |
| History / parameters | 1-row difference[^technical-feature-catalog-v1-1d2320657b931c88][^log-return-1d-7cb66530802f3b1c] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^log-return-1d-7cb66530802f3b1c] |

## Interpretation and limitations

- This is a log return. If a simple percentage return is needed, use 100 * (exp(value) - 1); do not relabel the raw value as an exact simple return.[^log-return-1d-7cb66530802f3b1c]
- Keep historical returns, opening gaps, intraday moves, and close location separate. A historical lookback does not define a future forecast horizon.[^log-return-1d-7cb66530802f3b1c]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^log-return-1d-7cb66530802f3b1c]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^log-return-1d-7cb66530802f3b1c]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^log-return-1d-7cb66530802f3b1c]

- [Log Return 10D](log-return-10d.md) — source-listed peer.[^log-return-1d-7cb66530802f3b1c]
- [Log Return 3D](log-return-3d.md) — source-listed peer.[^log-return-1d-7cb66530802f3b1c]
- [Log Return 5D](log-return-5d.md) — source-listed peer.[^log-return-1d-7cb66530802f3b1c]
- [Log Return 20D](log-return-20d.md) — source-listed peer.[^log-return-1d-7cb66530802f3b1c]

### Explicitly named formula inputs

- [Close](close.md) — named in the definition.[^log-return-1d-7cb66530802f3b1c]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^log-return-1d-7cb66530802f3b1c]: [Log Return 1D — source card](../sources/log-return-1d-7cb66530802f3b1c.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

