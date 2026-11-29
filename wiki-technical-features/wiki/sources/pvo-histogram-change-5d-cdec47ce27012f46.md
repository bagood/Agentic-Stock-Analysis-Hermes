---
type: source
title: PVO Histogram Change 5D — source card
description: 'Reference card for PVO Histogram Change 5D: definition, scale, history, availability, and interpretation.'
source_id: pvo-histogram-change-5d-cdec47ce27012f46
corpus: technical-features
original_path: features/pvo-histogram-change-5d.md
raw_file: raw/pvo-histogram-change-5d-cdec47ce27012f46/features/pvo-histogram-change-5d.md
content_sha256: 4e2ff144429599e470b7142eede7a93f24a683901aa6e43a13c82b16757a0f67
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
- entities/pvo-histogram-change-5d.md
concepts:
- concepts/percentage-volume-oscillator.md
sources:
- id: pvo-histogram-change-5d-cdec47ce27012f46
  resource: ../../raw/pvo-histogram-change-5d-cdec47ce27012f46/features/pvo-histogram-change-5d.md
  title: features/pvo-histogram-change-5d.md
---

# PVO Histogram Change 5D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **PVO Histogram Change 5D**, in the **Percentage Volume Oscillator** navigation family, as: Histogram(t) - Histogram(t-5)[^pvo-histogram-change-5d-cdec47ce27012f46]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | percentage points (2 means 2%)[^pvo-histogram-change-5d-cdec47ce27012f46] |
| Historical observations / parameters | 12/26/9 EMA; change adds 5 rows; recursive history[^pvo-histogram-change-5d-cdec47ce27012f46] |
| Publication lag (sessions) | 0[^pvo-histogram-change-5d-cdec47ce27012f46] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^pvo-histogram-change-5d-cdec47ce27012f46]

## Interpretation notes

- Read 2 as 2%, not 200%. Changes and histogram differences remain in percentage-point units.[^pvo-histogram-change-5d-cdec47ce27012f46]
- PVO compares volume EMAs. Its sign describes their volume relationship and does not by itself establish price direction.[^pvo-histogram-change-5d-cdec47ce27012f46]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^pvo-histogram-change-5d-cdec47ce27012f46]

## Connections

- [PVO Histogram Change 5D](../entities/pvo-histogram-change-5d.md) — canonical feature documentation.
- [Percentage Volume Oscillator](../concepts/percentage-volume-oscillator.md) — family interpretation and related measurements.
- [PVO Histogram](pvo-histogram-7594ad0970594dd1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-histogram-change-5d-cdec47ce27012f46]
- [PVO Signal](pvo-signal-9372441fd37d5d93.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-histogram-change-5d-cdec47ce27012f46]
- [PVO Value](pvo-value-3218f48141fc55fa.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-histogram-change-5d-cdec47ce27012f46]
- [PVO Positive](pvo-positive-9b2ee89577247318.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-histogram-change-5d-cdec47ce27012f46]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^pvo-histogram-change-5d-cdec47ce27012f46]

[^pvo-histogram-change-5d-cdec47ce27012f46]: [Original features/pvo-histogram-change-5d.md](../../raw/pvo-histogram-change-5d-cdec47ce27012f46/features/pvo-histogram-change-5d.md)
<!-- END GENERATED -->

## Human notes

