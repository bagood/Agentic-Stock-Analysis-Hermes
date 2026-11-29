---
type: entity
title: ATR Percent 14D
description: Definition, scale, history, lag, interpretation, and source-listed peers for ATR Percent 14D.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 2
sources:
- id: atr-percent-14d-0da91ff67c410918
  resource: ../sources/atr-percent-14d-0da91ff67c410918.md
  title: ATR Percent 14D — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
feature_name: ATR Percent 14D
family: Volatility
semantic_contract:
  meaning: EWM(true range, alpha=1/14, adjust=False, min_periods=14) / Close
  unit_scale: decimal ratio
  lookback_sessions: 14; recursive history and prior close
  publication_lag_sessions: 0
---

# ATR Percent 14D

<!-- BEGIN GENERATED -->
## Identity and definition

Exact feature identifier: `ATR Percent 14D`. Family: [Volatility](../concepts/volatility.md). The catalog and card give the same definition:[^technical-feature-catalog-v1-1d2320657b931c88][^atr-percent-14d-0da91ff67c410918]

EWM(true range, alpha=1/14, adjust=False, min_periods=14) / Close[^technical-feature-catalog-v1-1d2320657b931c88][^atr-percent-14d-0da91ff67c410918]

## Measurement contract

| Property | Documented value |
|---|---|
| Output format / unit / scale | decimal ratio[^technical-feature-catalog-v1-1d2320657b931c88][^atr-percent-14d-0da91ff67c410918] |
| History / parameters | 14; recursive history and prior close[^technical-feature-catalog-v1-1d2320657b931c88][^atr-percent-14d-0da91ff67c410918] |
| Publication lag (sessions) | 0[^technical-feature-catalog-v1-1d2320657b931c88][^atr-percent-14d-0da91ff67c410918] |

## Interpretation and limitations

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^atr-percent-14d-0da91ff67c410918]
- Use these features for movement magnitude and comparisons across lookbacks. Volatility alone does not identify price direction.[^atr-percent-14d-0da91ff67c410918]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^atr-percent-14d-0da91ff67c410918]

Historical windows count trading observations, include the current row unless prior rows are explicit, and are not forecast horizons or guaranteed convergence warmups.[^atr-percent-14d-0da91ff67c410918]

## Inputs and relationships

The expression and history above identify the documented calculation dependencies. Intermediates such as bands, stops, EMAs or cumulative series are named terms; a related link does not guarantee a supplied value.[^atr-percent-14d-0da91ff67c410918]

- [Realized Volatility 60D](realized-volatility-60d.md) — source-listed peer.[^atr-percent-14d-0da91ff67c410918]
- [Realized Volatility 20D](realized-volatility-20d.md) — source-listed peer.[^atr-percent-14d-0da91ff67c410918]
- [Realized Volatility 5D](realized-volatility-5d.md) — source-listed peer.[^atr-percent-14d-0da91ff67c410918]
- [Volatility 5D to 20D Ratio](volatility-5d-to-20d-ratio.md) — source-listed peer.[^atr-percent-14d-0da91ff67c410918]

### Explicitly named formula inputs

- [Close](close.md) — named in the definition.[^atr-percent-14d-0da91ff67c410918]

> Synthesis: This list matches literal documented field names in the formula. It does not expand undocumented algorithms or reinterpret every related peer as an input. Availability must be checked in actual data.

> Synthesis: For retrieval, request this exact name only after checking the actual DataFrame header. Treat the displayed unit as semantic metadata, not a storage dtype. Use the supplied feature directly when reconstruction inputs or the full algorithm are unavailable. Related peers support contextual reading; the formula, rather than a peer link, establishes a calculation dependency.

[Schema and field inventory](../concepts/dataset-schema.md) · [Methodology](../concepts/feature-methodology.md) · [Pandas guidance](../concepts/schema-aware-analysis.md)

## Evidence boundary

> Synthesis: Two accepted source IDs support this page. The catalog was reconstructed from local cards; this meets the materialization contract without establishing independent corroboration. No data values or statistical results are asserted here.

[^atr-percent-14d-0da91ff67c410918]: [ATR Percent 14D — source card](../sources/atr-percent-14d-0da91ff67c410918.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

