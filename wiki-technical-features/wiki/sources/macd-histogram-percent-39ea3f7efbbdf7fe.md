---
type: source
title: MACD Histogram Percent — source card
description: 'Reference card for MACD Histogram Percent: definition, scale, history, availability, and interpretation.'
source_id: macd-histogram-percent-39ea3f7efbbdf7fe
corpus: technical-features
original_path: features/macd-histogram-percent.md
raw_file: raw/macd-histogram-percent-39ea3f7efbbdf7fe/features/macd-histogram-percent.md
content_sha256: 57a110362c968088e36dc2861b1cdb592dccc0a62077f45ca39d13ad93bd3e4c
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
- entities/macd-histogram-percent.md
concepts:
- concepts/macd.md
sources:
- id: macd-histogram-percent-39ea3f7efbbdf7fe
  resource: ../../raw/macd-histogram-percent-39ea3f7efbbdf7fe/features/macd-histogram-percent.md
  title: features/macd-histogram-percent.md
---

# MACD Histogram Percent — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **MACD Histogram Percent**, in the **MACD** navigation family, as: (raw MACD - raw signal) / EMA26[^macd-histogram-percent-39ea3f7efbbdf7fe]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^macd-histogram-percent-39ea3f7efbbdf7fe] |
| Historical observations / parameters | 12/26/9 EMA; change adds 5-row difference; recursive history[^macd-histogram-percent-39ea3f7efbbdf7fe] |
| Publication lag (sessions) | 0[^macd-histogram-percent-39ea3f7efbbdf7fe] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^macd-histogram-percent-39ea3f7efbbdf7fe]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^macd-histogram-percent-39ea3f7efbbdf7fe]
- Distinguish MACD level, signal, histogram, and histogram change. The Near 0 flags use an adaptive raw-histogram threshold, not a fixed threshold on the normalized Percent fields.[^macd-histogram-percent-39ea3f7efbbdf7fe]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^macd-histogram-percent-39ea3f7efbbdf7fe]

## Connections

- [MACD Histogram Percent](../entities/macd-histogram-percent.md) — canonical feature documentation.
- [MACD](../concepts/macd.md) — family interpretation and related measurements.
- [MACD Percent](macd-percent-b68c9557a599c629.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-histogram-percent-39ea3f7efbbdf7fe]
- [MACD Signal Percent](macd-signal-percent-b638939e3673f84a.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-histogram-percent-39ea3f7efbbdf7fe]
- [MACD Histogram Change 5D](macd-histogram-change-5d-654cece602253071.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-histogram-percent-39ea3f7efbbdf7fe]
- [MACD Non-Near 0 Positive](macd-non-near-0-positive-d08a84604e27101c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-histogram-percent-39ea3f7efbbdf7fe]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^macd-histogram-percent-39ea3f7efbbdf7fe]

[^macd-histogram-percent-39ea3f7efbbdf7fe]: [Original features/macd-histogram-percent.md](../../raw/macd-histogram-percent-39ea3f7efbbdf7fe/features/macd-histogram-percent.md)
<!-- END GENERATED -->

## Human notes

