---
type: entity
title: Foreign Net Value Intensity 60D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Foreign Net Value Intensity 60D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: foreign-net-value-intensity-60d-ab60144eb2b96daa
  resource: ../sources/foreign-net-value-intensity-60d-ab60144eb2b96daa.md
  title: Foreign Net Value Intensity 60D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Foreign Net Value Intensity 60D
family: Foreign flow
semantic_contract:
  meaning: sum(typical_price*(Foreign Buy-Foreign Sell),60) / sum(typical_price*Volume,60)
  unit_scale: decimal ratio
  lookback_sessions: 60 trading observation(s)
  publication_lag_sessions: 1
---

# Foreign Net Value Intensity 60D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Foreign Net Value Intensity 60D`. Family: [Foreign flow](../concepts/foreign-flow.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-value-intensity-60d-ab60144eb2b96daa]

sum(typical_price*(Foreign Buy-Foreign Sell),60) / sum(typical_price*Volume,60)[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-value-intensity-60d-ab60144eb2b96daa]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-value-intensity-60d-ab60144eb2b96daa] |
| History / parameters | 60 trading observation(s)[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-value-intensity-60d-ab60144eb2b96daa] |
| Publication lag (sessions) | 1[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-value-intensity-60d-ab60144eb2b96daa] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]
- typical_price = (High + Low + Close) / 3. Preserve that price basis where it appears in the definition.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]

- [Volume](volume.md) — source-listed peer.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]
- [Foreign Net Value Intensity 10D](foreign-net-value-intensity-10d.md) — source-listed peer.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]
- [Foreign Net Value Intensity 5D](foreign-net-value-intensity-5d.md) — source-listed peer.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]
- [Foreign Net Value Intensity 20D](foreign-net-value-intensity-20d.md) — source-listed peer.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]

### Explicitly named formula inputs

- `Foreign Buy` — named auxiliary input; no standalone catalog field contract or CSV-column guarantee is supplied.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]
- `Foreign Sell` — named auxiliary input; no standalone catalog field contract or CSV-column guarantee is supplied.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]
- [Volume](volume.md) — named in the definition.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^foreign-net-value-intensity-60d-ab60144eb2b96daa]: [Foreign Net Value Intensity 60D — source card](../sources/foreign-net-value-intensity-60d-ab60144eb2b96daa.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

