---
type: source
title: PVO Value — source card
description: 'Reference card for PVO Value: definition, scale, history, availability, and interpretation.'
source_id: pvo-value-3218f48141fc55fa
corpus: technical-features
original_path: features/pvo-value.md
raw_file: raw/pvo-value-3218f48141fc55fa/features/pvo-value.md
content_sha256: 25dca3129bf4b737b65defacb46d45ffa9c5ab75ac2259d906c8a7e00d3eda14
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
- entities/pvo-value.md
concepts:
- concepts/percentage-volume-oscillator.md
sources:
- id: pvo-value-3218f48141fc55fa
  resource: ../../raw/pvo-value-3218f48141fc55fa/features/pvo-value.md
  title: features/pvo-value.md
---

# PVO Value — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **PVO Value**, in the **Percentage Volume Oscillator** navigation family, as: 100*(EMA12(Volume)-EMA26(Volume))/EMA26(Volume)[^pvo-value-3218f48141fc55fa]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | percentage points (2 means 2%)[^pvo-value-3218f48141fc55fa] |
| Historical observations / parameters | 12/26/9 EMA; change adds 5 rows; recursive history[^pvo-value-3218f48141fc55fa] |
| Publication lag (sessions) | 0[^pvo-value-3218f48141fc55fa] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^pvo-value-3218f48141fc55fa]

## Interpretation notes

- Read 2 as 2%, not 200%. Changes and histogram differences remain in percentage-point units.[^pvo-value-3218f48141fc55fa]
- PVO compares volume EMAs. Its sign describes their volume relationship and does not by itself establish price direction.[^pvo-value-3218f48141fc55fa]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^pvo-value-3218f48141fc55fa]

## Connections

- [PVO Value](../entities/pvo-value.md) — canonical feature documentation.
- [Percentage Volume Oscillator](../concepts/percentage-volume-oscillator.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-value-3218f48141fc55fa]
- [PVO Signal](pvo-signal-9372441fd37d5d93.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-value-3218f48141fc55fa]
- [PVO Histogram](pvo-histogram-7594ad0970594dd1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-value-3218f48141fc55fa]
- [PVO Positive](pvo-positive-9b2ee89577247318.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-value-3218f48141fc55fa]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^pvo-value-3218f48141fc55fa]

[^pvo-value-3218f48141fc55fa]: [Original features/pvo-value.md](../../raw/pvo-value-3218f48141fc55fa/features/pvo-value.md)
<!-- END GENERATED -->

## Human notes

