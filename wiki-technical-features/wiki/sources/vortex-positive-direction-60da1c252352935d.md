---
type: source
title: Vortex Positive Direction — source card
description: 'Reference card for Vortex Positive Direction: definition, scale, history, availability, and interpretation.'
source_id: vortex-positive-direction-60da1c252352935d
corpus: technical-features
original_path: features/vortex-positive-direction.md
raw_file: raw/vortex-positive-direction-60da1c252352935d/features/vortex-positive-direction.md
content_sha256: e7b1731e6554f98795806f44a539f64034405f072ed738f955d517b1cd01b091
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
- entities/vortex-positive-direction.md
concepts:
- concepts/vortex.md
sources:
- id: vortex-positive-direction-60da1c252352935d
  resource: ../../raw/vortex-positive-direction-60da1c252352935d/features/vortex-positive-direction.md
  title: features/vortex-positive-direction.md
---

# Vortex Positive Direction — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Vortex Positive Direction**, in the **Vortex** navigation family, as: 1 when Vortex Spread > 0; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^vortex-positive-direction-60da1c252352935d]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^vortex-positive-direction-60da1c252352935d] |
| Historical observations / parameters | 14 trading observation(s)[^vortex-positive-direction-60da1c252352935d] |
| Publication lag (sessions) | 0[^vortex-positive-direction-60da1c252352935d] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^vortex-positive-direction-60da1c252352935d]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^vortex-positive-direction-60da1c252352935d]
- Use Positive and Negative together; the spread states their difference. A direction flag gives the comparison result without its magnitude.[^vortex-positive-direction-60da1c252352935d]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^vortex-positive-direction-60da1c252352935d]

## Connections

- [Vortex Positive Direction](../entities/vortex-positive-direction.md) — canonical feature documentation.
- [Vortex](../concepts/vortex.md) — family interpretation and related measurements.
- [Vortex Spread](vortex-spread-72574ea13902d126.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^vortex-positive-direction-60da1c252352935d]
- [Vortex Positive](vortex-positive-01bfca5c30b71844.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^vortex-positive-direction-60da1c252352935d]
- [Vortex Negative](vortex-negative-4ef3c1aeddbd5a85.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^vortex-positive-direction-60da1c252352935d]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^vortex-positive-direction-60da1c252352935d]

[^vortex-positive-direction-60da1c252352935d]: [Original features/vortex-positive-direction.md](../../raw/vortex-positive-direction-60da1c252352935d/features/vortex-positive-direction.md)
<!-- END GENERATED -->

## Human notes

