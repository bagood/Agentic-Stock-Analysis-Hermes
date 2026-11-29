---
type: source
title: PVO Histogram — source card
description: 'Reference card for PVO Histogram: definition, scale, history, availability, and interpretation.'
source_id: pvo-histogram-7594ad0970594dd1
corpus: technical-features
original_path: features/pvo-histogram.md
raw_file: raw/pvo-histogram-7594ad0970594dd1/features/pvo-histogram.md
content_sha256: 4ffcb8378a173892edd903660f131c73bc38ee120cea9676dfd7b8ca7d98d4a8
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
- entities/pvo-histogram.md
concepts:
- concepts/percentage-volume-oscillator.md
sources:
- id: pvo-histogram-7594ad0970594dd1
  resource: ../../raw/pvo-histogram-7594ad0970594dd1/features/pvo-histogram.md
  title: features/pvo-histogram.md
---

# PVO Histogram — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **PVO Histogram**, in the **Percentage Volume Oscillator** navigation family, as: PVO - signal[^pvo-histogram-7594ad0970594dd1]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | percentage points (2 means 2%)[^pvo-histogram-7594ad0970594dd1] |
| Historical observations / parameters | 12/26/9 EMA; change adds 5 rows; recursive history[^pvo-histogram-7594ad0970594dd1] |
| Publication lag (sessions) | 0[^pvo-histogram-7594ad0970594dd1] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^pvo-histogram-7594ad0970594dd1]

## Interpretation notes

- Read 2 as 2%, not 200%. Changes and histogram differences remain in percentage-point units.[^pvo-histogram-7594ad0970594dd1]
- PVO compares volume EMAs. Its sign describes their volume relationship and does not by itself establish price direction.[^pvo-histogram-7594ad0970594dd1]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^pvo-histogram-7594ad0970594dd1]

## Connections

- [PVO Histogram](../entities/pvo-histogram.md) — canonical feature documentation.
- [Percentage Volume Oscillator](../concepts/percentage-volume-oscillator.md) — family interpretation and related measurements.
- [PVO Value](pvo-value-3218f48141fc55fa.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-histogram-7594ad0970594dd1]
- [PVO Signal](pvo-signal-9372441fd37d5d93.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-histogram-7594ad0970594dd1]
- [PVO Histogram Change 5D](pvo-histogram-change-5d-cdec47ce27012f46.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-histogram-7594ad0970594dd1]
- [PVO Positive](pvo-positive-9b2ee89577247318.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-histogram-7594ad0970594dd1]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^pvo-histogram-7594ad0970594dd1]

[^pvo-histogram-7594ad0970594dd1]: [Original features/pvo-histogram.md](../../raw/pvo-histogram-7594ad0970594dd1/features/pvo-histogram.md)
<!-- END GENERATED -->

## Human notes

