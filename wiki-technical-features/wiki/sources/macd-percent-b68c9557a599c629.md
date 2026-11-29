---
type: source
title: MACD Percent — source card
description: 'Reference card for MACD Percent: definition, scale, history, availability, and interpretation.'
source_id: macd-percent-b68c9557a599c629
corpus: technical-features
original_path: features/macd-percent.md
raw_file: raw/macd-percent-b68c9557a599c629/features/macd-percent.md
content_sha256: 1d06faf4ffd2969f7558ffce8f0255ead62572950f6b63e2036777c3893b3ff0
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
- entities/macd-percent.md
concepts:
- concepts/macd.md
sources:
- id: macd-percent-b68c9557a599c629
  resource: ../../raw/macd-percent-b68c9557a599c629/features/macd-percent.md
  title: features/macd-percent.md
---

# MACD Percent — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **MACD Percent**, in the **MACD** navigation family, as: (EMA12 - EMA26) / EMA26[^macd-percent-b68c9557a599c629]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^macd-percent-b68c9557a599c629] |
| Historical observations / parameters | 12/26/9 EMA; change adds 5-row difference; recursive history[^macd-percent-b68c9557a599c629] |
| Publication lag (sessions) | 0[^macd-percent-b68c9557a599c629] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^macd-percent-b68c9557a599c629]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^macd-percent-b68c9557a599c629]
- Distinguish MACD level, signal, histogram, and histogram change. The Near 0 flags use an adaptive raw-histogram threshold, not a fixed threshold on the normalized Percent fields.[^macd-percent-b68c9557a599c629]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^macd-percent-b68c9557a599c629]

## Connections

- [MACD Percent](../entities/macd-percent.md) — canonical feature documentation.
- [MACD](../concepts/macd.md) — family interpretation and related measurements.
- [MACD Signal Percent](macd-signal-percent-b638939e3673f84a.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-percent-b68c9557a599c629]
- [MACD Histogram Percent](macd-histogram-percent-39ea3f7efbbdf7fe.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-percent-b68c9557a599c629]
- [MACD Non-Near 0 Positive](macd-non-near-0-positive-d08a84604e27101c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-percent-b68c9557a599c629]
- [MACD Histogram Change 5D](macd-histogram-change-5d-654cece602253071.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-percent-b68c9557a599c629]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^macd-percent-b68c9557a599c629]

[^macd-percent-b68c9557a599c629]: [Original features/macd-percent.md](../../raw/macd-percent-b68c9557a599c629/features/macd-percent.md)
<!-- END GENERATED -->

## Human notes

