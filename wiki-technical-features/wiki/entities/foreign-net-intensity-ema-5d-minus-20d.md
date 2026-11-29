---
type: entity
title: Foreign Net Intensity EMA 5D Minus 20D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Foreign Net Intensity EMA 5D Minus
  20D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b
  resource: ../sources/foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b.md
  title: Foreign Net Intensity EMA 5D Minus 20D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Foreign Net Intensity EMA 5D Minus 20D
family: Foreign flow
semantic_contract:
  meaning: EMA5(Net Intensity 1D) - EMA20(Net Intensity 1D)
  unit_scale: ratio difference
  lookback_sessions: 5/20 EMA; recursive history
  publication_lag_sessions: 1
---

# Foreign Net Intensity EMA 5D Minus 20D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Foreign Net Intensity EMA 5D Minus 20D`. Family: [Foreign flow](../concepts/foreign-flow.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]

EMA5(Net Intensity 1D) - EMA20(Net Intensity 1D)[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | ratio difference[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b] |
| History / parameters | 5/20 EMA; recursive history[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b] |
| Publication lag (sessions) | 1[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b] |

## Interpretation and limitations

- This is a difference between ratio-valued quantities, not their percentage rate of change. Preserve the stated ordering of the subtraction.[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]

- [Foreign Net Intensity 1D](foreign-net-intensity-1d.md) — source-listed peer.[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]
- [Foreign Net Intensity 5D](foreign-net-intensity-5d.md) — source-listed peer.[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]
- [Foreign Net Intensity 20D](foreign-net-intensity-20d.md) — source-listed peer.[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]
- [Foreign Net Intensity Acceleration 5D](foreign-net-intensity-acceleration-5d.md) — source-listed peer.[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]: [Foreign Net Intensity EMA 5D Minus 20D — source card](../sources/foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

