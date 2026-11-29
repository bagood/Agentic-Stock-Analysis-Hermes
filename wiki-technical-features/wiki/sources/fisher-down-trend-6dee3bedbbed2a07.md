---
type: source
title: Fisher Down Trend — source card
description: 'Reference card for Fisher Down Trend: definition, scale, history, availability, and interpretation.'
source_id: fisher-down-trend-6dee3bedbbed2a07
corpus: technical-features
original_path: features/fisher-down-trend.md
raw_file: raw/fisher-down-trend-6dee3bedbbed2a07/features/fisher-down-trend.md
content_sha256: e68ab6187d3ab46a12715bdd44caf898cb6adbeb8a181f2248289ec75e7db22f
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
- entities/fisher-down-trend.md
concepts:
- concepts/fisher-transform.md
sources:
- id: fisher-down-trend-6dee3bedbbed2a07
  resource: ../../raw/fisher-down-trend-6dee3bedbbed2a07/features/fisher-down-trend.md
  title: features/fisher-down-trend.md
---

# Fisher Down Trend — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Fisher Down Trend**, in the **Fisher transform** navigation family, as: 1 when Fisher <= -2; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^fisher-down-trend-6dee3bedbbed2a07]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^fisher-down-trend-6dee3bedbbed2a07] |
| Historical observations / parameters | 10 trading observation(s)[^fisher-down-trend-6dee3bedbbed2a07] |
| Publication lag (sessions) | 0[^fisher-down-trend-6dee3bedbbed2a07] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^fisher-down-trend-6dee3bedbbed2a07]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^fisher-down-trend-6dee3bedbbed2a07]
- Distinguish the transform, previous-value trigger, spread, and change. A reversal flag identifies a comparison change without specifying the new direction.[^fisher-down-trend-6dee3bedbbed2a07]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^fisher-down-trend-6dee3bedbbed2a07]

## Connections

- [Fisher Down Trend](../entities/fisher-down-trend.md) — canonical feature documentation.
- [Fisher transform](../concepts/fisher-transform.md) — family interpretation and related measurements.
- [Fisher Transform](fisher-transform-44035031608bb6fb.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-down-trend-6dee3bedbbed2a07]
- [Fisher Up trend](fisher-up-trend-14419d7d90160fcf.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-down-trend-6dee3bedbbed2a07]
- [Fisher Change 5D](fisher-change-5d-6f2cd504dc92e494.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-down-trend-6dee3bedbbed2a07]
- [Fisher Transform Trigger](fisher-transform-trigger-a78ad92c576aeeb1.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^fisher-down-trend-6dee3bedbbed2a07]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^fisher-down-trend-6dee3bedbbed2a07]

[^fisher-down-trend-6dee3bedbbed2a07]: [Original features/fisher-down-trend.md](../../raw/fisher-down-trend-6dee3bedbbed2a07/features/fisher-down-trend.md)
<!-- END GENERATED -->

## Human notes

