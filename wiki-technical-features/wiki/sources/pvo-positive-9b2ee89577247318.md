---
type: source
title: PVO Positive — source card
description: 'Reference card for PVO Positive: definition, scale, history, availability, and interpretation.'
source_id: pvo-positive-9b2ee89577247318
corpus: technical-features
original_path: features/pvo-positive.md
raw_file: raw/pvo-positive-9b2ee89577247318/features/pvo-positive.md
content_sha256: 0cf3de4132730cec06b3a05e215190725477984e0601d4d775b54d3982bf1b28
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
- entities/pvo-positive.md
concepts:
- concepts/percentage-volume-oscillator.md
sources:
- id: pvo-positive-9b2ee89577247318
  resource: ../../raw/pvo-positive-9b2ee89577247318/features/pvo-positive.md
  title: features/pvo-positive.md
---

# PVO Positive — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **PVO Positive**, in the **Percentage Volume Oscillator** navigation family, as: 1 when PVO > 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^pvo-positive-9b2ee89577247318]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^pvo-positive-9b2ee89577247318] |
| Historical observations / parameters | 12/26/9 EMA; recursive history[^pvo-positive-9b2ee89577247318] |
| Publication lag (sessions) | 0[^pvo-positive-9b2ee89577247318] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^pvo-positive-9b2ee89577247318]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^pvo-positive-9b2ee89577247318]
- PVO compares volume EMAs. Its sign describes their volume relationship and does not by itself establish price direction.[^pvo-positive-9b2ee89577247318]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^pvo-positive-9b2ee89577247318]

## Connections

- [PVO Positive](../entities/pvo-positive.md) — canonical feature documentation.
- [Percentage Volume Oscillator](../concepts/percentage-volume-oscillator.md) — family interpretation and related measurements.
- [PVO Value](pvo-value-3218f48141fc55fa.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-positive-9b2ee89577247318]
- [PVO Signal](pvo-signal-9372441fd37d5d93.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-positive-9b2ee89577247318]
- [PVO Histogram](pvo-histogram-7594ad0970594dd1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-positive-9b2ee89577247318]
- [PVO Histogram Change 5D](pvo-histogram-change-5d-cdec47ce27012f46.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^pvo-positive-9b2ee89577247318]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^pvo-positive-9b2ee89577247318]

[^pvo-positive-9b2ee89577247318]: [Original features/pvo-positive.md](../../raw/pvo-positive-9b2ee89577247318/features/pvo-positive.md)
<!-- END GENERATED -->

## Human notes

