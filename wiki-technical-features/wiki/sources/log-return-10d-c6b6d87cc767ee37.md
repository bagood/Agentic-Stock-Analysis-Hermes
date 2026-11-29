---
type: source
title: Log Return 10D — source card
description: 'Reference card for Log Return 10D: definition, scale, history, availability, and interpretation.'
source_id: log-return-10d-c6b6d87cc767ee37
corpus: technical-features
original_path: features/log-return-10d.md
raw_file: raw/log-return-10d-c6b6d87cc767ee37/features/log-return-10d.md
content_sha256: db724fbada2acc653cd8433940600171e5d4b51a3f3c906e0a1165565a87f879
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
- entities/log-return-10d.md
concepts:
- concepts/price-returns-and-momentum.md
sources:
- id: log-return-10d-c6b6d87cc767ee37
  resource: ../../raw/log-return-10d-c6b6d87cc767ee37/features/log-return-10d.md
  title: features/log-return-10d.md
---

# Log Return 10D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Log Return 10D**, in the **Price returns and momentum** navigation family, as: log(Close(t)) - log(Close(t-10))[^log-return-10d-c6b6d87cc767ee37]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | natural-log return[^log-return-10d-c6b6d87cc767ee37] |
| Historical observations / parameters | 10-row difference[^log-return-10d-c6b6d87cc767ee37] |
| Publication lag (sessions) | 0[^log-return-10d-c6b6d87cc767ee37] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^log-return-10d-c6b6d87cc767ee37]

## Interpretation notes

- This is a log return. If a simple percentage return is needed, use 100 * (exp(value) - 1); do not relabel the raw value as an exact simple return.[^log-return-10d-c6b6d87cc767ee37]
- Keep historical returns, opening gaps, intraday moves, and close location separate. A historical lookback does not define a future forecast horizon.[^log-return-10d-c6b6d87cc767ee37]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^log-return-10d-c6b6d87cc767ee37]

## Connections

- [Log Return 10D](../entities/log-return-10d.md) — canonical feature documentation.
- [Price returns and momentum](../concepts/price-returns-and-momentum.md) — family interpretation and related measurements.
- [Log Return 3D](log-return-3d-eea0b7c9744947a3.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^log-return-10d-c6b6d87cc767ee37]
- [Log Return 1D](log-return-1d-7cb66530802f3b1c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^log-return-10d-c6b6d87cc767ee37]
- [Log Return 5D](log-return-5d-f1f7413a7912a5c7.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^log-return-10d-c6b6d87cc767ee37]
- [Log Return 20D](log-return-20d-cfab14a1a03cc63a.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^log-return-10d-c6b6d87cc767ee37]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^log-return-10d-c6b6d87cc767ee37]

[^log-return-10d-c6b6d87cc767ee37]: [Original features/log-return-10d.md](../../raw/log-return-10d-c6b6d87cc767ee37/features/log-return-10d.md)
<!-- END GENERATED -->

## Human notes

