---
type: source
title: MACD Histogram Change 5D — source card
description: 'Reference card for MACD Histogram Change 5D: definition, scale, history, availability, and interpretation.'
source_id: macd-histogram-change-5d-654cece602253071
corpus: technical-features
original_path: features/macd-histogram-change-5d.md
raw_file: raw/macd-histogram-change-5d-654cece602253071/features/macd-histogram-change-5d.md
content_sha256: 2ba88f3341da4926d2a8c0d05dea18b5893db6687306b170f9d04187dc1dc3b3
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
- entities/macd-histogram-change-5d.md
concepts:
- concepts/macd.md
sources:
- id: macd-histogram-change-5d-654cece602253071
  resource: ../../raw/macd-histogram-change-5d-654cece602253071/features/macd-histogram-change-5d.md
  title: features/macd-histogram-change-5d.md
---

# MACD Histogram Change 5D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **MACD Histogram Change 5D**, in the **MACD** navigation family, as: MACD Histogram Percent(t) - MACD Histogram Percent(t-5)[^macd-histogram-change-5d-654cece602253071]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^macd-histogram-change-5d-654cece602253071] |
| Historical observations / parameters | 12/26/9 EMA; change adds 5-row difference; recursive history[^macd-histogram-change-5d-654cece602253071] |
| Publication lag (sessions) | 0[^macd-histogram-change-5d-654cece602253071] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^macd-histogram-change-5d-654cece602253071]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^macd-histogram-change-5d-654cece602253071]
- Distinguish MACD level, signal, histogram, and histogram change. The Near 0 flags use an adaptive raw-histogram threshold, not a fixed threshold on the normalized Percent fields.[^macd-histogram-change-5d-654cece602253071]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^macd-histogram-change-5d-654cece602253071]

## Connections

- [MACD Histogram Change 5D](../entities/macd-histogram-change-5d.md) — canonical feature documentation.
- [MACD](../concepts/macd.md) — family interpretation and related measurements.
- [MACD Histogram Percent](macd-histogram-percent-39ea3f7efbbdf7fe.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-histogram-change-5d-654cece602253071]
- [MACD Non-Near 0 Positive](macd-non-near-0-positive-d08a84604e27101c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-histogram-change-5d-654cece602253071]
- [MACD Percent](macd-percent-b68c9557a599c629.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-histogram-change-5d-654cece602253071]
- [MACD Non-Near 0 Negative](macd-non-near-0-negative-946008fa57c20050.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-histogram-change-5d-654cece602253071]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^macd-histogram-change-5d-654cece602253071]

[^macd-histogram-change-5d-654cece602253071]: [Original features/macd-histogram-change-5d.md](../../raw/macd-histogram-change-5d-654cece602253071/features/macd-histogram-change-5d.md)
<!-- END GENERATED -->

## Human notes

