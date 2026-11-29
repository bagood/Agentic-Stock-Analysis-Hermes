---
type: source
title: Fisher Transform Trigger — source card
description: 'Reference card for Fisher Transform Trigger: definition, scale, history, availability, and interpretation.'
source_id: fisher-transform-trigger-a78ad92c576aeeb1
corpus: technical-features
original_path: features/fisher-transform-trigger.md
raw_file: raw/fisher-transform-trigger-a78ad92c576aeeb1/features/fisher-transform-trigger.md
content_sha256: aae0260954f2f4a9c674a2b0bde3ad7c556a01d57819f080792cc34e269fbcff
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
- entities/fisher-transform-trigger.md
concepts:
- concepts/fisher-transform.md
sources:
- id: fisher-transform-trigger-a78ad92c576aeeb1
  resource: ../../raw/fisher-transform-trigger-a78ad92c576aeeb1/features/fisher-transform-trigger.md
  title: features/fisher-transform-trigger.md
---

# Fisher Transform Trigger — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Fisher Transform Trigger**, in the **Fisher transform** navigation family, as: Previous Fisher value[^fisher-transform-trigger-a78ad92c576aeeb1]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | dimensionless transform units[^fisher-transform-trigger-a78ad92c576aeeb1] |
| Historical observations / parameters | 10; recursive smoothing; trigger adds 1 and change adds 5 rows[^fisher-transform-trigger-a78ad92c576aeeb1] |
| Publication lag (sessions) | 0[^fisher-transform-trigger-a78ad92c576aeeb1] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^fisher-transform-trigger-a78ad92c576aeeb1]

## Interpretation notes

- Distinguish the transform, previous-value trigger, spread, and change. A reversal flag identifies a comparison change without specifying the new direction.[^fisher-transform-trigger-a78ad92c576aeeb1]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^fisher-transform-trigger-a78ad92c576aeeb1]

## Connections

- [Fisher Transform Trigger](../entities/fisher-transform-trigger.md) — canonical feature documentation.
- [Fisher transform](../concepts/fisher-transform.md) — family interpretation and related measurements.
- [Fisher Transform](fisher-transform-44035031608bb6fb.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-transform-trigger-a78ad92c576aeeb1]
- [Fisher Change 5D](fisher-change-5d-6f2cd504dc92e494.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-transform-trigger-a78ad92c576aeeb1]
- [Fisher Spread](fisher-spread-68fa67422e42a1b9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-transform-trigger-a78ad92c576aeeb1]
- [Fisher Up trend](fisher-up-trend-14419d7d90160fcf.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-transform-trigger-a78ad92c576aeeb1]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^fisher-transform-trigger-a78ad92c576aeeb1]

[^fisher-transform-trigger-a78ad92c576aeeb1]: [Original features/fisher-transform-trigger.md](../../raw/fisher-transform-trigger-a78ad92c576aeeb1/features/fisher-transform-trigger.md)
<!-- END GENERATED -->

## Human notes

