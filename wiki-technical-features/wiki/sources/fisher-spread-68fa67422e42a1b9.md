---
type: source
title: Fisher Spread — source card
description: 'Reference card for Fisher Spread: definition, scale, history, availability, and interpretation.'
source_id: fisher-spread-68fa67422e42a1b9
corpus: technical-features
original_path: features/fisher-spread.md
raw_file: raw/fisher-spread-68fa67422e42a1b9/features/fisher-spread.md
content_sha256: 7af2d013d0c3ba12e7ca05ddc433c276ef46adf1d5afe5993fcd31d379c5a166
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
- entities/fisher-spread.md
concepts:
- concepts/fisher-transform.md
sources:
- id: fisher-spread-68fa67422e42a1b9
  resource: ../../raw/fisher-spread-68fa67422e42a1b9/features/fisher-spread.md
  title: features/fisher-spread.md
---

# Fisher Spread — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Fisher Spread**, in the **Fisher transform** navigation family, as: Fisher - trigger[^fisher-spread-68fa67422e42a1b9]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | dimensionless transform units[^fisher-spread-68fa67422e42a1b9] |
| Historical observations / parameters | 10; recursive smoothing; trigger adds 1 and change adds 5 rows[^fisher-spread-68fa67422e42a1b9] |
| Publication lag (sessions) | 0[^fisher-spread-68fa67422e42a1b9] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^fisher-spread-68fa67422e42a1b9]

## Interpretation notes

- Distinguish the transform, previous-value trigger, spread, and change. A reversal flag identifies a comparison change without specifying the new direction.[^fisher-spread-68fa67422e42a1b9]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^fisher-spread-68fa67422e42a1b9]

## Connections

- [Fisher Spread](../entities/fisher-spread.md) — canonical feature documentation.
- [Fisher transform](../concepts/fisher-transform.md) — family interpretation and related measurements.
- [Fisher Transform](fisher-transform-44035031608bb6fb.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-spread-68fa67422e42a1b9]
- [Fisher Transform Trigger](fisher-transform-trigger-a78ad92c576aeeb1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-spread-68fa67422e42a1b9]
- [Fisher Change 5D](fisher-change-5d-6f2cd504dc92e494.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-spread-68fa67422e42a1b9]
- [Fisher Up trend](fisher-up-trend-14419d7d90160fcf.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-spread-68fa67422e42a1b9]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^fisher-spread-68fa67422e42a1b9]

[^fisher-spread-68fa67422e42a1b9]: [Original features/fisher-spread.md](../../raw/fisher-spread-68fa67422e42a1b9/features/fisher-spread.md)
<!-- END GENERATED -->

## Human notes

