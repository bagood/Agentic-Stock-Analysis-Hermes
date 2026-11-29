---
type: source
title: Realized Volatility 5D — source card
description: 'Reference card for Realized Volatility 5D: definition, scale, history, availability, and interpretation.'
source_id: realized-volatility-5d-26fa6fb2eae45a35
corpus: technical-features
original_path: features/realized-volatility-5d.md
raw_file: raw/realized-volatility-5d-26fa6fb2eae45a35/features/realized-volatility-5d.md
content_sha256: ee00239c51679d7342e4c8cc7abd478d20e86bae2c6ce792a6b3b057501e07c0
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
- entities/realized-volatility-5d.md
concepts:
- concepts/volatility.md
sources:
- id: realized-volatility-5d-26fa6fb2eae45a35
  resource: ../../raw/realized-volatility-5d-26fa6fb2eae45a35/features/realized-volatility-5d.md
  title: features/realized-volatility-5d.md
---

# Realized Volatility 5D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Realized Volatility 5D**, in the **Volatility** navigation family, as: population std(log return 1D,5) * sqrt(252)[^realized-volatility-5d-26fa6fb2eae45a35]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | annualized decimal volatility[^realized-volatility-5d-26fa6fb2eae45a35] |
| Historical observations / parameters | 5 returns plus prior close[^realized-volatility-5d-26fa6fb2eae45a35] |
| Publication lag (sessions) | 0[^realized-volatility-5d-26fa6fb2eae45a35] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^realized-volatility-5d-26fa6fb2eae45a35]

## Interpretation notes

- Read 0.20 as 20% annualized volatility. The sqrt(252) factor annualizes the historical estimate; it is not a 5-, 10-, or 20-session expected return.[^realized-volatility-5d-26fa6fb2eae45a35]
- Use these features for movement magnitude and comparisons across lookbacks. Volatility alone does not identify price direction.[^realized-volatility-5d-26fa6fb2eae45a35]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^realized-volatility-5d-26fa6fb2eae45a35]

## Connections

- [Realized Volatility 5D](../entities/realized-volatility-5d.md) — canonical feature documentation.
- [Volatility](../concepts/volatility.md) — family interpretation and related measurements.
- [Realized Volatility 60D](realized-volatility-60d-a3a0424c807130a7.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^realized-volatility-5d-26fa6fb2eae45a35]
- [Realized Volatility 20D](realized-volatility-20d-303d7bd207d7f544.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^realized-volatility-5d-26fa6fb2eae45a35]
- [Volatility 5D to 20D Ratio](volatility-5d-to-20d-ratio-6a052590cd36c1f0.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^realized-volatility-5d-26fa6fb2eae45a35]
- [Volatility 20D to 60D Ratio](volatility-20d-to-60d-ratio-f3d971a087721d87.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^realized-volatility-5d-26fa6fb2eae45a35]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^realized-volatility-5d-26fa6fb2eae45a35]

[^realized-volatility-5d-26fa6fb2eae45a35]: [Original features/realized-volatility-5d.md](../../raw/realized-volatility-5d-26fa6fb2eae45a35/features/realized-volatility-5d.md)
<!-- END GENERATED -->

## Human notes

