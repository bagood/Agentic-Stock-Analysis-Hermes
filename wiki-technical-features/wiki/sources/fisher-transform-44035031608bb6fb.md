---
type: source
title: Fisher Transform — source card
description: 'Reference card for Fisher Transform: definition, scale, history, availability, and interpretation.'
source_id: fisher-transform-44035031608bb6fb
corpus: technical-features
original_path: features/fisher-transform.md
raw_file: raw/fisher-transform-44035031608bb6fb/features/fisher-transform.md
content_sha256: 207ce213d14092b8a1654a45d53c552fa1700fbe5ce66148d6624d29704fe02c
created: '2026-11-14T01:54:34Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T01:59:03Z'
coverage:
  complete: true
  total_lines: 34
  ranges:
  - - 1
    - 34
limitations:
- The card contains interpretation context, not observed market-data values or a complete backend implementation.
entities:
- entities/fisher-transform.md
concepts:
- concepts/fisher-transform.md
sources:
- id: fisher-transform-44035031608bb6fb
  resource: ../../raw/fisher-transform-44035031608bb6fb/features/fisher-transform.md
  title: features/fisher-transform.md
---

# Fisher Transform — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Fisher Transform**, in the **Fisher transform** navigation family, as: Ehlers Fisher transform of price[^fisher-transform-44035031608bb6fb]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | dimensionless transform units[^fisher-transform-44035031608bb6fb] |
| Historical observations / parameters | 10; recursive smoothing; trigger adds 1 and change adds 5 rows[^fisher-transform-44035031608bb6fb] |
| Publication lag (sessions) | 0[^fisher-transform-44035031608bb6fb] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^fisher-transform-44035031608bb6fb]

## Interpretation notes

- Distinguish the transform, previous-value trigger, spread, and change. A reversal flag identifies a comparison change without specifying the new direction.[^fisher-transform-44035031608bb6fb]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^fisher-transform-44035031608bb6fb]

## Connections

- [Fisher Transform](../entities/fisher-transform.md) — canonical feature documentation.
- [Fisher transform](../concepts/fisher-transform.md) — family interpretation and related measurements.
- [Fisher Transform Trigger](fisher-transform-trigger-a78ad92c576aeeb1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-transform-44035031608bb6fb]
- [Fisher Change 5D](fisher-change-5d-6f2cd504dc92e494.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-transform-44035031608bb6fb]
- [Fisher Spread](fisher-spread-68fa67422e42a1b9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-transform-44035031608bb6fb]
- [Fisher Up trend](fisher-up-trend-14419d7d90160fcf.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-transform-44035031608bb6fb]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^fisher-transform-44035031608bb6fb]

[^fisher-transform-44035031608bb6fb]: [Original features/fisher-transform.md](../../raw/fisher-transform-44035031608bb6fb/features/fisher-transform.md)
<!-- END GENERATED -->

## Human notes

