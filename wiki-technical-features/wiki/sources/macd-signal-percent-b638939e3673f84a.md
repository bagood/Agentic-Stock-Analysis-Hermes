---
type: source
title: MACD Signal Percent — source card
description: 'Reference card for MACD Signal Percent: definition, scale, history, availability, and interpretation.'
source_id: macd-signal-percent-b638939e3673f84a
corpus: technical-features
original_path: features/macd-signal-percent.md
raw_file: raw/macd-signal-percent-b638939e3673f84a/features/macd-signal-percent.md
content_sha256: 843c05bb173fa18c87646d1e707a753c08beae8b814f3b706ea05903cb92cc33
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
- entities/macd-signal-percent.md
concepts:
- concepts/macd.md
sources:
- id: macd-signal-percent-b638939e3673f84a
  resource: ../../raw/macd-signal-percent-b638939e3673f84a/features/macd-signal-percent.md
  title: features/macd-signal-percent.md
---

# MACD Signal Percent — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **MACD Signal Percent**, in the **MACD** navigation family, as: EMA9 of raw MACD / EMA26[^macd-signal-percent-b638939e3673f84a]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^macd-signal-percent-b638939e3673f84a] |
| Historical observations / parameters | 12/26/9 EMA; change adds 5-row difference; recursive history[^macd-signal-percent-b638939e3673f84a] |
| Publication lag (sessions) | 0[^macd-signal-percent-b638939e3673f84a] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^macd-signal-percent-b638939e3673f84a]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^macd-signal-percent-b638939e3673f84a]
- Distinguish MACD level, signal, histogram, and histogram change. The Near 0 flags use an adaptive raw-histogram threshold, not a fixed threshold on the normalized Percent fields.[^macd-signal-percent-b638939e3673f84a]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^macd-signal-percent-b638939e3673f84a]

## Connections

- [MACD Signal Percent](../entities/macd-signal-percent.md) — canonical feature documentation.
- [MACD](../concepts/macd.md) — family interpretation and related measurements.
- [MACD Percent](macd-percent-b68c9557a599c629.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-signal-percent-b638939e3673f84a]
- [MACD Histogram Percent](macd-histogram-percent-39ea3f7efbbdf7fe.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-signal-percent-b638939e3673f84a]
- [MACD Non-Near 0 Positive](macd-non-near-0-positive-d08a84604e27101c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-signal-percent-b638939e3673f84a]
- [MACD Histogram Change 5D](macd-histogram-change-5d-654cece602253071.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^macd-signal-percent-b638939e3673f84a]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^macd-signal-percent-b638939e3673f84a]

[^macd-signal-percent-b638939e3673f84a]: [Original features/macd-signal-percent.md](../../raw/macd-signal-percent-b638939e3673f84a/features/macd-signal-percent.md)
<!-- END GENERATED -->

## Human notes

