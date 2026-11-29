---
type: entity
title: Foreign Net Intensity Acceleration 5D
description: Definition, scale, history, lag, interpretation, and source-listed peers for Foreign Net Intensity Acceleration
  5D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: foreign-net-intensity-acceleration-5d-e2945e87cc935992
  resource: ../sources/foreign-net-intensity-acceleration-5d-e2945e87cc935992.md
  title: Foreign Net Intensity Acceleration 5D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Foreign Net Intensity Acceleration 5D
family: Foreign flow
semantic_contract:
  meaning: Net Intensity(t) - 2*Net Intensity(t-5) + Net Intensity(t-10)
  unit_scale: ratio difference
  lookback_sessions: 10-row second difference
  publication_lag_sessions: 1
---

# Foreign Net Intensity Acceleration 5D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Foreign Net Intensity Acceleration 5D`. Family: [Foreign flow](../concepts/foreign-flow.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-intensity-acceleration-5d-e2945e87cc935992]

Net Intensity(t) - 2*Net Intensity(t-5) + Net Intensity(t-10)[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-intensity-acceleration-5d-e2945e87cc935992]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | ratio difference[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-intensity-acceleration-5d-e2945e87cc935992] |
| History / parameters | 10-row second difference[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-intensity-acceleration-5d-e2945e87cc935992] |
| Publication lag (sessions) | 1[^technical-feature-catalog-v1-1d2320657b931c88][^foreign-net-intensity-acceleration-5d-e2945e87cc935992] |

## Interpretation and limitations

- This is a difference between ratio-valued quantities, not their percentage rate of change. Preserve the stated ordering of the subtraction.[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]
- This is a second difference. Its sign describes a change in net-intensity movement, not necessarily the sign of net intensity itself.[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]

- [Foreign Net Intensity 1D](foreign-net-intensity-1d.md) — source-listed peer.[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]
- [Foreign Net Intensity 5D](foreign-net-intensity-5d.md) — source-listed peer.[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]
- [Foreign Net Intensity 10D](foreign-net-intensity-10d.md) — source-listed peer.[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]
- [Foreign Net Intensity EMA 5D Minus 20D](foreign-net-intensity-ema-5d-minus-20d.md) — source-listed peer.[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]: [Foreign Net Intensity Acceleration 5D — source card](../sources/foreign-net-intensity-acceleration-5d-e2945e87cc935992.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

