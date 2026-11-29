---
type: source
title: PVO Signal — source card
description: 'Reference card for PVO Signal: definition, scale, history, availability, and interpretation.'
source_id: pvo-signal-9372441fd37d5d93
corpus: technical-features
original_path: features/pvo-signal.md
raw_file: raw/pvo-signal-9372441fd37d5d93/features/pvo-signal.md
content_sha256: 9275829991b4198812bc538dccf920d078d86b673e24d1b2a201b4c9f7dc5f50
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
- entities/pvo-signal.md
concepts:
- concepts/percentage-volume-oscillator.md
sources:
- id: pvo-signal-9372441fd37d5d93
  resource: ../../raw/pvo-signal-9372441fd37d5d93/features/pvo-signal.md
  title: features/pvo-signal.md
---

# PVO Signal — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **PVO Signal**, in the **Percentage Volume Oscillator** navigation family, as: EMA9 of PVO[^pvo-signal-9372441fd37d5d93]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | percentage points (2 means 2%)[^pvo-signal-9372441fd37d5d93] |
| Historical observations / parameters | 12/26/9 EMA; change adds 5 rows; recursive history[^pvo-signal-9372441fd37d5d93] |
| Publication lag (sessions) | 0[^pvo-signal-9372441fd37d5d93] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^pvo-signal-9372441fd37d5d93]

## Interpretation notes

- Read 2 as 2%, not 200%. Changes and histogram differences remain in percentage-point units.[^pvo-signal-9372441fd37d5d93]
- PVO compares volume EMAs. Its sign describes their volume relationship and does not by itself establish price direction.[^pvo-signal-9372441fd37d5d93]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^pvo-signal-9372441fd37d5d93]

## Connections

- [PVO Signal](../entities/pvo-signal.md) — canonical feature documentation.
- [Percentage Volume Oscillator](../concepts/percentage-volume-oscillator.md) — family interpretation and related measurements.
- [PVO Histogram](pvo-histogram-7594ad0970594dd1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-signal-9372441fd37d5d93]
- [PVO Value](pvo-value-3218f48141fc55fa.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-signal-9372441fd37d5d93]
- [PVO Positive](pvo-positive-9b2ee89577247318.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-signal-9372441fd37d5d93]
- [PVO Histogram Change 5D](pvo-histogram-change-5d-cdec47ce27012f46.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-signal-9372441fd37d5d93]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^pvo-signal-9372441fd37d5d93]

[^pvo-signal-9372441fd37d5d93]: [Original features/pvo-signal.md](../../raw/pvo-signal-9372441fd37d5d93/features/pvo-signal.md)
<!-- END GENERATED -->

## Human notes

