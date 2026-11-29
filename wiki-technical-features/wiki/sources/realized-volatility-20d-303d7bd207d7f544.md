---
type: source
title: Realized Volatility 20D — source card
description: 'Reference card for Realized Volatility 20D: definition, scale, history, availability, and interpretation.'
source_id: realized-volatility-20d-303d7bd207d7f544
corpus: technical-features
original_path: features/realized-volatility-20d.md
raw_file: raw/realized-volatility-20d-303d7bd207d7f544/features/realized-volatility-20d.md
content_sha256: 70cf4c72b28db9ff722517fa333d41ede2a207cf90851c80d18af9d9bd8bede9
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
- entities/realized-volatility-20d.md
concepts:
- concepts/volatility.md
sources:
- id: realized-volatility-20d-303d7bd207d7f544
  resource: ../../raw/realized-volatility-20d-303d7bd207d7f544/features/realized-volatility-20d.md
  title: features/realized-volatility-20d.md
---

# Realized Volatility 20D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Realized Volatility 20D**, in the **Volatility** navigation family, as: population std(log return 1D,20) * sqrt(252)[^realized-volatility-20d-303d7bd207d7f544]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | annualized decimal volatility[^realized-volatility-20d-303d7bd207d7f544] |
| Historical observations / parameters | 20 returns plus prior close[^realized-volatility-20d-303d7bd207d7f544] |
| Publication lag (sessions) | 0[^realized-volatility-20d-303d7bd207d7f544] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^realized-volatility-20d-303d7bd207d7f544]

## Interpretation notes

- Read 0.20 as 20% annualized volatility. The sqrt(252) factor annualizes the historical estimate; it is not a 5-, 10-, or 20-session expected return.[^realized-volatility-20d-303d7bd207d7f544]
- Use these features for movement magnitude and comparisons across lookbacks. Volatility alone does not identify price direction.[^realized-volatility-20d-303d7bd207d7f544]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^realized-volatility-20d-303d7bd207d7f544]

## Connections

- [Realized Volatility 20D](../entities/realized-volatility-20d.md) — canonical feature documentation.
- [Volatility](../concepts/volatility.md) — family interpretation and related measurements.
- [Realized Volatility 60D](realized-volatility-60d-a3a0424c807130a7.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^realized-volatility-20d-303d7bd207d7f544]
- [Realized Volatility 5D](realized-volatility-5d-26fa6fb2eae45a35.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^realized-volatility-20d-303d7bd207d7f544]
- [Volatility 5D to 20D Ratio](volatility-5d-to-20d-ratio-6a052590cd36c1f0.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^realized-volatility-20d-303d7bd207d7f544]
- [Volatility 20D to 60D Ratio](volatility-20d-to-60d-ratio-f3d971a087721d87.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^realized-volatility-20d-303d7bd207d7f544]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^realized-volatility-20d-303d7bd207d7f544]

[^realized-volatility-20d-303d7bd207d7f544]: [Original features/realized-volatility-20d.md](../../raw/realized-volatility-20d-303d7bd207d7f544/features/realized-volatility-20d.md)
<!-- END GENERATED -->

## Human notes

