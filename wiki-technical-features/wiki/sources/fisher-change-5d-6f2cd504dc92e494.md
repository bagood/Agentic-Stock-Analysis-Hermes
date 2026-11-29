---
type: source
title: Fisher Change 5D — source card
description: 'Reference card for Fisher Change 5D: definition, scale, history, availability, and interpretation.'
source_id: fisher-change-5d-6f2cd504dc92e494
corpus: technical-features
original_path: features/fisher-change-5d.md
raw_file: raw/fisher-change-5d-6f2cd504dc92e494/features/fisher-change-5d.md
content_sha256: 02ea5cfb06fd211e8524bdf5b302651180c0666d5444e32d16eb7a066be10a49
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
- entities/fisher-change-5d.md
concepts:
- concepts/fisher-transform.md
sources:
- id: fisher-change-5d-6f2cd504dc92e494
  resource: ../../raw/fisher-change-5d-6f2cd504dc92e494/features/fisher-change-5d.md
  title: features/fisher-change-5d.md
---

# Fisher Change 5D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Fisher Change 5D**, in the **Fisher transform** navigation family, as: Fisher(t) - Fisher(t-5)[^fisher-change-5d-6f2cd504dc92e494]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | dimensionless transform units[^fisher-change-5d-6f2cd504dc92e494] |
| Historical observations / parameters | 10; recursive smoothing; trigger adds 1 and change adds 5 rows[^fisher-change-5d-6f2cd504dc92e494] |
| Publication lag (sessions) | 0[^fisher-change-5d-6f2cd504dc92e494] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^fisher-change-5d-6f2cd504dc92e494]

## Interpretation notes

- Distinguish the transform, previous-value trigger, spread, and change. A reversal flag identifies a comparison change without specifying the new direction.[^fisher-change-5d-6f2cd504dc92e494]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^fisher-change-5d-6f2cd504dc92e494]

## Connections

- [Fisher Change 5D](../entities/fisher-change-5d.md) — canonical feature documentation.
- [Fisher transform](../concepts/fisher-transform.md) — family interpretation and related measurements.
- [Fisher Transform](fisher-transform-44035031608bb6fb.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-change-5d-6f2cd504dc92e494]
- [Fisher Transform Trigger](fisher-transform-trigger-a78ad92c576aeeb1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-change-5d-6f2cd504dc92e494]
- [Fisher Spread](fisher-spread-68fa67422e42a1b9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-change-5d-6f2cd504dc92e494]
- [Fisher Up trend](fisher-up-trend-14419d7d90160fcf.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-change-5d-6f2cd504dc92e494]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^fisher-change-5d-6f2cd504dc92e494]

[^fisher-change-5d-6f2cd504dc92e494]: [Original features/fisher-change-5d.md](../../raw/fisher-change-5d-6f2cd504dc92e494/features/fisher-change-5d.md)
<!-- END GENERATED -->

## Human notes

