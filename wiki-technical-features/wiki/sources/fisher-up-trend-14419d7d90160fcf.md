---
type: source
title: Fisher Up trend — source card
description: 'Reference card for Fisher Up trend: definition, scale, history, availability, and interpretation.'
source_id: fisher-up-trend-14419d7d90160fcf
corpus: technical-features
original_path: features/fisher-up-trend.md
raw_file: raw/fisher-up-trend-14419d7d90160fcf/features/fisher-up-trend.md
content_sha256: bb3c962f4aade267e1d9a0d292fe6215bafcfcf43eb5a7a77a2e133570a8d9db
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
- entities/fisher-up-trend.md
concepts:
- concepts/fisher-transform.md
sources:
- id: fisher-up-trend-14419d7d90160fcf
  resource: ../../raw/fisher-up-trend-14419d7d90160fcf/features/fisher-up-trend.md
  title: features/fisher-up-trend.md
---

# Fisher Up trend — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Fisher Up trend**, in the **Fisher transform** navigation family, as: 1 when Fisher >= 2; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^fisher-up-trend-14419d7d90160fcf]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^fisher-up-trend-14419d7d90160fcf] |
| Historical observations / parameters | 10 trading observation(s)[^fisher-up-trend-14419d7d90160fcf] |
| Publication lag (sessions) | 0[^fisher-up-trend-14419d7d90160fcf] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^fisher-up-trend-14419d7d90160fcf]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^fisher-up-trend-14419d7d90160fcf]
- Distinguish the transform, previous-value trigger, spread, and change. A reversal flag identifies a comparison change without specifying the new direction.[^fisher-up-trend-14419d7d90160fcf]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^fisher-up-trend-14419d7d90160fcf]

## Connections

- [Fisher Up trend](../entities/fisher-up-trend.md) — canonical feature documentation.
- [Fisher transform](../concepts/fisher-transform.md) — family interpretation and related measurements.
- [Fisher Transform](fisher-transform-44035031608bb6fb.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-up-trend-14419d7d90160fcf]
- [Fisher Down Trend](fisher-down-trend-6dee3bedbbed2a07.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-up-trend-14419d7d90160fcf]
- [Fisher Change 5D](fisher-change-5d-6f2cd504dc92e494.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-up-trend-14419d7d90160fcf]
- [Fisher Transform Trigger](fisher-transform-trigger-a78ad92c576aeeb1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-up-trend-14419d7d90160fcf]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^fisher-up-trend-14419d7d90160fcf]

[^fisher-up-trend-14419d7d90160fcf]: [Original features/fisher-up-trend.md](../../raw/fisher-up-trend-14419d7d90160fcf/features/fisher-up-trend.md)
<!-- END GENERATED -->

## Human notes

