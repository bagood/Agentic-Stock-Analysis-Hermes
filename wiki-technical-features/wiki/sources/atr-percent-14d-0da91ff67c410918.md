---
type: source
title: ATR Percent 14D — source card
description: 'Reference card for ATR Percent 14D: definition, scale, history, availability, and interpretation.'
source_id: atr-percent-14d-0da91ff67c410918
corpus: technical-features
original_path: features/atr-percent-14d.md
raw_file: raw/atr-percent-14d-0da91ff67c410918/features/atr-percent-14d.md
content_sha256: ce115776a021d7b4a4bf1aa9fa724b92dde6d81d1954c214fc5653e5369a16dd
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
- entities/atr-percent-14d.md
concepts:
- concepts/volatility.md
sources:
- id: atr-percent-14d-0da91ff67c410918
  resource: ../../raw/atr-percent-14d-0da91ff67c410918/features/atr-percent-14d.md
  title: features/atr-percent-14d.md
---

# ATR Percent 14D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **ATR Percent 14D**, in the **Volatility** navigation family, as: EWM(true range, alpha=1/14, adjust=False, min_periods=14) / Close[^atr-percent-14d-0da91ff67c410918]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^atr-percent-14d-0da91ff67c410918] |
| Historical observations / parameters | 14; recursive history and prior close[^atr-percent-14d-0da91ff67c410918] |
| Publication lag (sessions) | 0[^atr-percent-14d-0da91ff67c410918] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^atr-percent-14d-0da91ff67c410918]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^atr-percent-14d-0da91ff67c410918]
- Use these features for movement magnitude and comparisons across lookbacks. Volatility alone does not identify price direction.[^atr-percent-14d-0da91ff67c410918]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^atr-percent-14d-0da91ff67c410918]

## Connections

- [ATR Percent 14D](../entities/atr-percent-14d.md) — canonical feature documentation.
- [Volatility](../concepts/volatility.md) — family interpretation and related measurements.
- [Realized Volatility 60D](realized-volatility-60d-a3a0424c807130a7.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^atr-percent-14d-0da91ff67c410918]
- [Realized Volatility 20D](realized-volatility-20d-303d7bd207d7f544.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^atr-percent-14d-0da91ff67c410918]
- [Realized Volatility 5D](realized-volatility-5d-26fa6fb2eae45a35.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^atr-percent-14d-0da91ff67c410918]
- [Volatility 5D to 20D Ratio](volatility-5d-to-20d-ratio-6a052590cd36c1f0.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^atr-percent-14d-0da91ff67c410918]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^atr-percent-14d-0da91ff67c410918]

[^atr-percent-14d-0da91ff67c410918]: [Original features/atr-percent-14d.md](../../raw/atr-percent-14d-0da91ff67c410918/features/atr-percent-14d.md)
<!-- END GENERATED -->

## Human notes

