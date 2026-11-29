---
type: entity
title: Stochastic Oscillator Overbought
description: Definition, scale, history, lag, interpretation, and source-listed peers for Stochastic Oscillator Overbought.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: stochastic-oscillator-overbought-d0700d666a955c4a
  resource: ../sources/stochastic-oscillator-overbought-d0700d666a955c4a.md
  title: Stochastic Oscillator Overbought — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: Stochastic Oscillator Overbought
family: Stochastic oscillator
semantic_contract:
  meaning: 1 when K >= 80; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.
  unit_scale: binary 0/1
  lookback_sessions: 14/3/3
  publication_lag_sessions: 0
---

# Stochastic Oscillator Overbought

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `Stochastic Oscillator Overbought`. Family: [Stochastic oscillator](../concepts/stochastic-oscillator.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^stochastic-oscillator-overbought-d0700d666a955c4a]

1 when K >= 80; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^technical-feature-catalog-v1-1d2320657b931c88][^stochastic-oscillator-overbought-d0700d666a955c4a]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | binary 0/1[^technical-feature-catalog-v1-1d2320657b931c88][^stochastic-oscillator-overbought-d0700d666a955c4a] |
| History / parameters | 14/3/3[^technical-feature-catalog-v1-1d2320657b931c88][^stochastic-oscillator-overbought-d0700d666a955c4a] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^stochastic-oscillator-overbought-d0700d666a955c4a] |

## Interpretation and limitations

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^stochastic-oscillator-overbought-d0700d666a955c4a]
- The label records the stated threshold or band condition. It does not guarantee a reversal or supply a trade instruction.[^stochastic-oscillator-overbought-d0700d666a955c4a]
- Distinguish K, D, J, and K-minus-D. The catalog range for K/D does not constrain J or their spread to 0..100.[^stochastic-oscillator-overbought-d0700d666a955c4a]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^stochastic-oscillator-overbought-d0700d666a955c4a]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^stochastic-oscillator-overbought-d0700d666a955c4a]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^stochastic-oscillator-overbought-d0700d666a955c4a]

- [Stochastic K Value](stochastic-k-value.md) — source-listed peer.[^stochastic-oscillator-overbought-d0700d666a955c4a]
- [Stochastic D Value](stochastic-d-value.md) — source-listed peer.[^stochastic-oscillator-overbought-d0700d666a955c4a]
- [Stochastic Oscillator Oversold](stochastic-oscillator-oversold.md) — source-listed peer.[^stochastic-oscillator-overbought-d0700d666a955c4a]
- [Stochastic K Minus D](stochastic-k-minus-d.md) — source-listed peer.[^stochastic-oscillator-overbought-d0700d666a955c4a]

### Explicitly named formula inputs

> Synthesis: This brief definition does not name an exact catalog input field. Algorithm/intermediate names and history parameters are retained above; a full reconstruction needs additional implementation evidence.

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^stochastic-oscillator-overbought-d0700d666a955c4a]: [Stochastic Oscillator Overbought — source card](../sources/stochastic-oscillator-overbought-d0700d666a955c4a.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

