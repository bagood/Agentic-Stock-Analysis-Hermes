---
type: source
title: ADL Change 5D Normalized — source card
description: 'Reference card for ADL Change 5D Normalized: definition, scale, history, availability, and interpretation.'
source_id: adl-change-5d-normalized-3e28b6989553083b
corpus: technical-features
original_path: features/adl-change-5d-normalized.md
raw_file: raw/adl-change-5d-normalized-3e28b6989553083b/features/adl-change-5d-normalized.md
content_sha256: 4dbf6057c78930daf659a6aa23e3c847cfb47ea7d2021b7d1e96e3ef30d70db5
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
- entities/adl-change-5d-normalized.md
concepts:
- concepts/accumulation-distribution-line.md
sources:
- id: adl-change-5d-normalized-3e28b6989553083b
  resource: ../../raw/adl-change-5d-normalized-3e28b6989553083b/features/adl-change-5d-normalized.md
  title: features/adl-change-5d-normalized.md
---

# ADL Change 5D Normalized — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **ADL Change 5D Normalized**, in the **Accumulation Distribution Line** navigation family, as: (ADL(t)-ADL(t-5)) / mean(abs(ADL),20)[^adl-change-5d-normalized-3e28b6989553083b]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | dimensionless ratio[^adl-change-5d-normalized-3e28b6989553083b] |
| Historical observations / parameters | cumulative history plus 20 rows and 5-row difference[^adl-change-5d-normalized-3e28b6989553083b] |
| Publication lag (sessions) | 0[^adl-change-5d-normalized-3e28b6989553083b] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^adl-change-5d-normalized-3e28b6989553083b]

## Interpretation notes

- Interpret the ratio using its stated numerator and denominator. A value of 1 is equality of those quantities, not automatically a neutral market signal.[^adl-change-5d-normalized-3e28b6989553083b]
- Distinguish cumulative ADL slope from its normalized change. These features depend on cumulative history and are not raw money-flow amounts.[^adl-change-5d-normalized-3e28b6989553083b]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^adl-change-5d-normalized-3e28b6989553083b]

## Connections

- [ADL Change 5D Normalized](../entities/adl-change-5d-normalized.md) — canonical feature documentation.
- [Accumulation Distribution Line](../concepts/accumulation-distribution-line.md) — family interpretation and related measurements.
- [Accumulation Distribution Line Increasing](accumulation-distribution-line-increasin-2140706fd4e5a8de.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^adl-change-5d-normalized-3e28b6989553083b]
- [Accumulation Distribution Line Decreasing](accumulation-distribution-line-decreasin-5c5127744fbce53b.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^adl-change-5d-normalized-3e28b6989553083b]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^adl-change-5d-normalized-3e28b6989553083b]

[^adl-change-5d-normalized-3e28b6989553083b]: [Original features/adl-change-5d-normalized.md](../../raw/adl-change-5d-normalized-3e28b6989553083b/features/adl-change-5d-normalized.md)
<!-- END GENERATED -->

## Human notes

