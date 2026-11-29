---
type: source
title: Vortex Spread — source card
description: 'Reference card for Vortex Spread: definition, scale, history, availability, and interpretation.'
source_id: vortex-spread-72574ea13902d126
corpus: technical-features
original_path: features/vortex-spread.md
raw_file: raw/vortex-spread-72574ea13902d126/features/vortex-spread.md
content_sha256: 6e1b17c58a0ea9fd66f154b94c5c869cfd87de642d7a1c5a44b32665171cdcb9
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
- entities/vortex-spread.md
concepts:
- concepts/vortex.md
sources:
- id: vortex-spread-72574ea13902d126
  resource: ../../raw/vortex-spread-72574ea13902d126/features/vortex-spread.md
  title: features/vortex-spread.md
---

# Vortex Spread — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Vortex Spread**, in the **Vortex** navigation family, as: Vortex Positive - Vortex Negative[^vortex-spread-72574ea13902d126]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | ratio difference[^vortex-spread-72574ea13902d126] |
| Historical observations / parameters | 14 trading observation(s)[^vortex-spread-72574ea13902d126] |
| Publication lag (sessions) | 0[^vortex-spread-72574ea13902d126] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^vortex-spread-72574ea13902d126]

## Interpretation notes

- This is a difference between ratio-valued quantities, not their percentage rate of change. Preserve the stated ordering of the subtraction.[^vortex-spread-72574ea13902d126]
- Use Positive and Negative together; the spread states their difference. A direction flag gives the comparison result without its magnitude.[^vortex-spread-72574ea13902d126]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^vortex-spread-72574ea13902d126]

## Connections

- [Vortex Spread](../entities/vortex-spread.md) — canonical feature documentation.
- [Vortex](../concepts/vortex.md) — family interpretation and related measurements.
- [Vortex Positive](vortex-positive-01bfca5c30b71844.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^vortex-spread-72574ea13902d126]
- [Vortex Negative](vortex-negative-4ef3c1aeddbd5a85.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^vortex-spread-72574ea13902d126]
- [Vortex Positive Direction](vortex-positive-direction-60da1c252352935d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^vortex-spread-72574ea13902d126]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^vortex-spread-72574ea13902d126]

[^vortex-spread-72574ea13902d126]: [Original features/vortex-spread.md](../../raw/vortex-spread-72574ea13902d126/features/vortex-spread.md)
<!-- END GENERATED -->

## Human notes

