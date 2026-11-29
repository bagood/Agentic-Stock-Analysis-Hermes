---
type: source
title: Volatility 20D to 60D Ratio — source card
description: 'Reference card for Volatility 20D to 60D Ratio: definition, scale, history, availability, and interpretation.'
source_id: volatility-20d-to-60d-ratio-f3d971a087721d87
corpus: technical-features
original_path: features/volatility-20d-to-60d-ratio.md
raw_file: raw/volatility-20d-to-60d-ratio-f3d971a087721d87/features/volatility-20d-to-60d-ratio.md
content_sha256: 250cdb2c8911e745d9a00146484fd07b2a7e9992d0dae1015675d37413bc3dd4
created: '2026-11-14T01:54:34Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T01:59:03Z'
coverage:
  complete: true
  total_lines: 35
  ranges:
  - - 1
    - 35
limitations:
- The card contains interpretation context, not observed market-data values or a complete backend implementation.
entities:
- entities/volatility-20d-to-60d-ratio.md
concepts:
- concepts/volatility.md
sources:
- id: volatility-20d-to-60d-ratio-f3d971a087721d87
  resource: ../../raw/volatility-20d-to-60d-ratio-f3d971a087721d87/features/volatility-20d-to-60d-ratio.md
  title: features/volatility-20d-to-60d-ratio.md
---

# Volatility 20D to 60D Ratio — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Volatility 20D to 60D Ratio**, in the **Volatility** navigation family, as: Realized Volatility 20D / Realized Volatility 60D[^volatility-20d-to-60d-ratio-f3d971a087721d87]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | dimensionless ratio[^volatility-20d-to-60d-ratio-f3d971a087721d87] |
| Historical observations / parameters | 60 returns plus prior close[^volatility-20d-to-60d-ratio-f3d971a087721d87] |
| Publication lag (sessions) | 0[^volatility-20d-to-60d-ratio-f3d971a087721d87] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^volatility-20d-to-60d-ratio-f3d971a087721d87]

## Interpretation notes

- Interpret the ratio using its stated numerator and denominator. A value of 1 is equality of those quantities, not automatically a neutral market signal.[^volatility-20d-to-60d-ratio-f3d971a087721d87]
- Use these features for movement magnitude and comparisons across lookbacks. Volatility alone does not identify price direction.[^volatility-20d-to-60d-ratio-f3d971a087721d87]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^volatility-20d-to-60d-ratio-f3d971a087721d87]

## Connections

- [Volatility 20D to 60D Ratio](../entities/volatility-20d-to-60d-ratio.md) — canonical feature documentation.
- [Volatility](../concepts/volatility.md) — family interpretation and related measurements.
- [Realized Volatility 20D](realized-volatility-20d-303d7bd207d7f544.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volatility-20d-to-60d-ratio-f3d971a087721d87]
- [Realized Volatility 60D](realized-volatility-60d-a3a0424c807130a7.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volatility-20d-to-60d-ratio-f3d971a087721d87]
- [Volatility 5D to 20D Ratio](volatility-5d-to-20d-ratio-6a052590cd36c1f0.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volatility-20d-to-60d-ratio-f3d971a087721d87]
- [Realized Volatility 5D](realized-volatility-5d-26fa6fb2eae45a35.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volatility-20d-to-60d-ratio-f3d971a087721d87]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^volatility-20d-to-60d-ratio-f3d971a087721d87]

[^volatility-20d-to-60d-ratio-f3d971a087721d87]: [Original features/volatility-20d-to-60d-ratio.md](../../raw/volatility-20d-to-60d-ratio-f3d971a087721d87/features/volatility-20d-to-60d-ratio.md)
<!-- END GENERATED -->

## Human notes

