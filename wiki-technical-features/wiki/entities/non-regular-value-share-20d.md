---
type: entity
title: Non Regular Value Share 20D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Non Regular Value Share 20D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: non-regular-value-share-20d-36645b4fc3ef4a2f
  resource: ../sources/non-regular-value-share-20d-36645b4fc3ef4a2f.md
  title: Non Regular Value Share 20D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Non Regular Value Share 20D
family: Non-regular trading
semantic_contract:
  meaning: sum(Non Regular Value,20) / sum(typical_price*Volume,20)
  unit_scale: decimal ratio
  lookback_sessions: 20 trading observation(s)
  publication_lag_sessions: 1
---

# Non Regular Value Share 20D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Non Regular Value Share 20D`. Family: [Non-regular trading](../concepts/non-regular-trading.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-value-share-20d-36645b4fc3ef4a2f]

sum(Non Regular Value,20) / sum(typical_price*Volume,20)[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-value-share-20d-36645b4fc3ef4a2f]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-value-share-20d-36645b4fc3ef4a2f] |
| History / parameters | 20 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-value-share-20d-36645b4fc3ef4a2f] |
| Publication lag (sessions) | 1[^technical-feature-catalog-v1-1d2320657b931c88][^non-regular-value-share-20d-36645b4fc3ef4a2f] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^non-regular-value-share-20d-36645b4fc3ef4a2f]
- typical_price = (High + Low + Close) / 3. Preserve that price basis where it appears in the definition.[^non-regular-value-share-20d-36645b4fc3ef4a2f]
- Keep non-regular activity separate from regular-session activity. Shares, standardized activity, and average trade size describe activity without identifying buying or selling direction.[^non-regular-value-share-20d-36645b4fc3ef4a2f]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^non-regular-value-share-20d-36645b4fc3ef4a2f]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^non-regular-value-share-20d-36645b4fc3ef4a2f]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^non-regular-value-share-20d-36645b4fc3ef4a2f]

- [Volume](volume.md) — source-listed peer.[^non-regular-value-share-20d-36645b4fc3ef4a2f]
- [Non Regular Value Share 1D](non-regular-value-share-1d.md) — source-listed peer.[^non-regular-value-share-20d-36645b4fc3ef4a2f]
- [Non Regular Value Share 5D](non-regular-value-share-5d.md) — source-listed peer.[^non-regular-value-share-20d-36645b4fc3ef4a2f]
- [Non Regular Value Share 60D](non-regular-value-share-60d.md) — source-listed peer.[^non-regular-value-share-20d-36645b4fc3ef4a2f]

### Explicitly named formula inputs

- `Non Regular Value` — named auxiliary input; no standalone catalog field contract or CSV-column guarantee is supplied.[^non-regular-value-share-20d-36645b4fc3ef4a2f]
- [Volume](volume.md) — named in the definition.[^non-regular-value-share-20d-36645b4fc3ef4a2f]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^non-regular-value-share-20d-36645b4fc3ef4a2f]: [Non Regular Value Share 20D — source card](../sources/non-regular-value-share-20d-36645b4fc3ef4a2f.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

