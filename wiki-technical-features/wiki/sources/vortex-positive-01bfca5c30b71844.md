---
type: source
title: Vortex Positive — source card
description: 'Reference card for Vortex Positive: definition, scale, history, availability, and interpretation.'
source_id: vortex-positive-01bfca5c30b71844
corpus: technical-features
original_path: features/vortex-positive.md
raw_file: raw/vortex-positive-01bfca5c30b71844/features/vortex-positive.md
content_sha256: c01970efa4ab6a40678a95bf99cc3935d43c44c1490462b1a49ba71a9f1d9dce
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
- entities/vortex-positive.md
concepts:
- concepts/vortex.md
sources:
- id: vortex-positive-01bfca5c30b71844
  resource: ../../raw/vortex-positive-01bfca5c30b71844/features/vortex-positive.md
  title: features/vortex-positive.md
---

# Vortex Positive — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Vortex Positive**, in the **Vortex** navigation family, as: Positive Vortex movement / summed true range[^vortex-positive-01bfca5c30b71844]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | dimensionless ratio[^vortex-positive-01bfca5c30b71844] |
| Historical observations / parameters | 14 trading observation(s)[^vortex-positive-01bfca5c30b71844] |
| Publication lag (sessions) | 0[^vortex-positive-01bfca5c30b71844] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^vortex-positive-01bfca5c30b71844]

## Interpretation notes

- Interpret the ratio using its stated numerator and denominator. A value of 1 is equality of those quantities, not automatically a neutral market signal.[^vortex-positive-01bfca5c30b71844]
- Use Positive and Negative together; the spread states their difference. A direction flag gives the comparison result without its magnitude.[^vortex-positive-01bfca5c30b71844]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^vortex-positive-01bfca5c30b71844]

## Connections

- [Vortex Positive](../entities/vortex-positive.md) — canonical feature documentation.
- [Vortex](../concepts/vortex.md) — family interpretation and related measurements.
- [Vortex Positive Direction](vortex-positive-direction-60da1c252352935d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^vortex-positive-01bfca5c30b71844]
- [Vortex Spread](vortex-spread-72574ea13902d126.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^vortex-positive-01bfca5c30b71844]
- [Vortex Negative](vortex-negative-4ef3c1aeddbd5a85.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^vortex-positive-01bfca5c30b71844]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^vortex-positive-01bfca5c30b71844]

[^vortex-positive-01bfca5c30b71844]: [Original features/vortex-positive.md](../../raw/vortex-positive-01bfca5c30b71844/features/vortex-positive.md)
<!-- END GENERATED -->

## Human notes

