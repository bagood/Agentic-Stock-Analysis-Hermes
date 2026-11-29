---
type: entity
title: Foreign Flow Return Correlation 20D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Foreign Flow Return Correlation
  20D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: foreign-flow-return-correlation-20d-c92bd2740212a53d
  resource: ../sources/foreign-flow-return-correlation-20d-c92bd2740212a53d.md
  title: Foreign Flow Return Correlation 20D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Foreign Flow Return Correlation 20D
family: Foreign flow
semantic_contract:
  meaning: corr(Net Intensity 1D, log return 1D,20)
  unit_scale: correlation -1..1
  lookback_sessions: 20 plus prior close
  publication_lag_sessions: 1
---

# Foreign Flow Return Correlation 20D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Foreign Flow Return Correlation 20D`. Family: [Foreign flow](../concepts/foreign-flow.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-flow-return-correlation-20d-c92bd2740212a53d]

corr(Net Intensity 1D, log return 1D,20)[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-flow-return-correlation-20d-c92bd2740212a53d]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | correlation -1..1[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-flow-return-correlation-20d-c92bd2740212a53d] |
| History / parameters | 20 plus prior close[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-flow-return-correlation-20d-c92bd2740212a53d] |
| Publication lag (sessions) | 1[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-flow-return-correlation-20d-c92bd2740212a53d] |

## Interpretation and limitations

- Positive and negative values describe the sign of the historical association; zero describes no linear association in that window. Correlation does not establish causation or forecast direction.[^foreign-flow-return-correlation-20d-c92bd2740212a53d]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-flow-return-correlation-20d-c92bd2740212a53d]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-flow-return-correlation-20d-c92bd2740212a53d]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^foreign-flow-return-correlation-20d-c92bd2740212a53d]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^foreign-flow-return-correlation-20d-c92bd2740212a53d]

- [Foreign Net Intensity 1D](foreign-net-intensity-1d.md) — source-listed peer.[^foreign-flow-return-correlation-20d-c92bd2740212a53d]
- [Log Return 1D](log-return-1d.md) — source-listed peer.[^foreign-flow-return-correlation-20d-c92bd2740212a53d]
- [Foreign Flow Price Divergence 20D](foreign-flow-price-divergence-20d.md) — source-listed peer.[^foreign-flow-return-correlation-20d-c92bd2740212a53d]
- [Foreign Net Intensity 20D](foreign-net-intensity-20d.md) — source-listed peer.[^foreign-flow-return-correlation-20d-c92bd2740212a53d]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^foreign-flow-return-correlation-20d-c92bd2740212a53d]: [Foreign Flow Return Correlation 20D — source card](../sources/foreign-flow-return-correlation-20d-c92bd2740212a53d.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

