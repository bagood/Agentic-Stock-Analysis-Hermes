---
type: source
title: Vortex Negative — source card
description: 'Reference card for Vortex Negative: definition, scale, history, availability, and interpretation.'
source_id: vortex-negative-4ef3c1aeddbd5a85
corpus: technical-features
original_path: features/vortex-negative.md
raw_file: raw/vortex-negative-4ef3c1aeddbd5a85/features/vortex-negative.md
content_sha256: c075bcf18fca4e16cd13456e34a139eefdafc5c56f2e9b055b2b8eec2b06bae5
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
- entities/vortex-negative.md
concepts:
- concepts/vortex.md
sources:
- id: vortex-negative-4ef3c1aeddbd5a85
  resource: ../../raw/vortex-negative-4ef3c1aeddbd5a85/features/vortex-negative.md
  title: features/vortex-negative.md
---

# Vortex Negative — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Vortex Negative**, in the **Vortex** navigation family, as: Negative Vortex movement / summed true range[^vortex-negative-4ef3c1aeddbd5a85]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | dimensionless ratio[^vortex-negative-4ef3c1aeddbd5a85] |
| Historical observations / parameters | 14 trading observation(s)[^vortex-negative-4ef3c1aeddbd5a85] |
| Publication lag (sessions) | 0[^vortex-negative-4ef3c1aeddbd5a85] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^vortex-negative-4ef3c1aeddbd5a85]

## Interpretation notes

- Interpret the ratio using its stated numerator and denominator. A value of 1 is equality of those quantities, not automatically a neutral market signal.[^vortex-negative-4ef3c1aeddbd5a85]
- Use Positive and Negative together; the spread states their difference. A direction flag gives the comparison result without its magnitude.[^vortex-negative-4ef3c1aeddbd5a85]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^vortex-negative-4ef3c1aeddbd5a85]

## Connections

- [Vortex Negative](../entities/vortex-negative.md) — canonical feature documentation.
- [Vortex](../concepts/vortex.md) — family interpretation and related measurements.
- [Vortex Positive](vortex-positive-01bfca5c30b71844.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^vortex-negative-4ef3c1aeddbd5a85]
- [Vortex Positive Direction](vortex-positive-direction-60da1c252352935d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^vortex-negative-4ef3c1aeddbd5a85]
- [Vortex Spread](vortex-spread-72574ea13902d126.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^vortex-negative-4ef3c1aeddbd5a85]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^vortex-negative-4ef3c1aeddbd5a85]

[^vortex-negative-4ef3c1aeddbd5a85]: [Original features/vortex-negative.md](../../raw/vortex-negative-4ef3c1aeddbd5a85/features/vortex-negative.md)
<!-- END GENERATED -->

## Human notes

