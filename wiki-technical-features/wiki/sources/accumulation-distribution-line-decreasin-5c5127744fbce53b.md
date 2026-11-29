---
type: source
title: Accumulation Distribution Line Decreasing — source card
description: 'Reference card for Accumulation Distribution Line Decreasing: definition, scale, history, availability, and
  interpretation.'
source_id: accumulation-distribution-line-decreasin-5c5127744fbce53b
corpus: technical-features
original_path: features/accumulation-distribution-line-decreasing.md
raw_file: raw/accumulation-distribution-line-decreasin-5c5127744fbce53b/features/accumulation-distribution-line-decreasing.md
content_sha256: 805d3d8769fda42997e8ee82fec1ce0533e22929730b433b3d5e2020e54a6bde
created: '2026-11-14T01:54:34Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T01:59:03Z'
coverage:
  complete: true
  total_lines: 33
  ranges:
  - - 1
    - 33
limitations:
- The card contains interpretation context, not observed market-data values or a complete backend implementation.
entities:
- entities/accumulation-distribution-line-decreasing.md
concepts:
- concepts/accumulation-distribution-line.md
sources:
- id: accumulation-distribution-line-decreasin-5c5127744fbce53b
  resource: ../../raw/accumulation-distribution-line-decreasin-5c5127744fbce53b/features/accumulation-distribution-line-decreasing.md
  title: features/accumulation-distribution-line-decreasing.md
---

# Accumulation Distribution Line Decreasing — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Accumulation Distribution Line Decreasing**, in the **Accumulation Distribution Line** navigation family, as: 1 when normalized least-squares slope of previous 5 cumulative ADL observations < 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^accumulation-distribution-line-decreasin-5c5127744fbce53b]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^accumulation-distribution-line-decreasin-5c5127744fbce53b] |
| Historical observations / parameters | cumulative history plus prior 5-row slope[^accumulation-distribution-line-decreasin-5c5127744fbce53b] |
| Publication lag (sessions) | 0[^accumulation-distribution-line-decreasin-5c5127744fbce53b] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^accumulation-distribution-line-decreasin-5c5127744fbce53b]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^accumulation-distribution-line-decreasin-5c5127744fbce53b]
- Distinguish cumulative ADL slope from its normalized change. These features depend on cumulative history and are not raw money-flow amounts.[^accumulation-distribution-line-decreasin-5c5127744fbce53b]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^accumulation-distribution-line-decreasin-5c5127744fbce53b]

## Connections

- [Accumulation Distribution Line Decreasing](../entities/accumulation-distribution-line-decreasing.md) — canonical feature documentation.
- [Accumulation Distribution Line](../concepts/accumulation-distribution-line.md) — family interpretation and related measurements.
- [Accumulation Distribution Line Increasing](accumulation-distribution-line-increasin-2140706fd4e5a8de.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^accumulation-distribution-line-decreasin-5c5127744fbce53b]
- [ADL Change 5D Normalized](adl-change-5d-normalized-3e28b6989553083b.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^accumulation-distribution-line-decreasin-5c5127744fbce53b]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^accumulation-distribution-line-decreasin-5c5127744fbce53b]

[^accumulation-distribution-line-decreasin-5c5127744fbce53b]: [Original features/accumulation-distribution-line-decreasing.md](../../raw/accumulation-distribution-line-decreasin-5c5127744fbce53b/features/accumulation-distribution-line-decreasing.md)
<!-- END GENERATED -->

## Human notes

