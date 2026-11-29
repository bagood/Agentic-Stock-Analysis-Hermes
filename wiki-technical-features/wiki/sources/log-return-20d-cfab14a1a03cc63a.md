---
type: source
title: Log Return 20D — source card
description: 'Reference card for Log Return 20D: definition, scale, history, availability, and interpretation.'
source_id: log-return-20d-cfab14a1a03cc63a
corpus: technical-features
original_path: features/log-return-20d.md
raw_file: raw/log-return-20d-cfab14a1a03cc63a/features/log-return-20d.md
content_sha256: 4ee3707991629126b3ac1a9c9f4334e2b88d914bf04a997b23d843f6e4c1b261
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
- entities/log-return-20d.md
concepts:
- concepts/price-returns-and-momentum.md
sources:
- id: log-return-20d-cfab14a1a03cc63a
  resource: ../../raw/log-return-20d-cfab14a1a03cc63a/features/log-return-20d.md
  title: features/log-return-20d.md
---

# Log Return 20D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Log Return 20D**, in the **Price returns and momentum** navigation family, as: log(Close(t)) - log(Close(t-20))[^log-return-20d-cfab14a1a03cc63a]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | natural-log return[^log-return-20d-cfab14a1a03cc63a] |
| Historical observations / parameters | 20-row difference[^log-return-20d-cfab14a1a03cc63a] |
| Publication lag (sessions) | 0[^log-return-20d-cfab14a1a03cc63a] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^log-return-20d-cfab14a1a03cc63a]

## Interpretation notes

- This is a log return. If a simple percentage return is needed, use 100 * (exp(value) - 1); do not relabel the raw value as an exact simple return.[^log-return-20d-cfab14a1a03cc63a]
- Keep historical returns, opening gaps, intraday moves, and close location separate. A historical lookback does not define a future forecast horizon.[^log-return-20d-cfab14a1a03cc63a]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^log-return-20d-cfab14a1a03cc63a]

## Connections

- [Log Return 20D](../entities/log-return-20d.md) — canonical feature documentation.
- [Price returns and momentum](../concepts/price-returns-and-momentum.md) — family interpretation and related measurements.
- [Log Return 10D](log-return-10d-c6b6d87cc767ee37.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^log-return-20d-cfab14a1a03cc63a]
- [Log Return 3D](log-return-3d-eea0b7c9744947a3.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^log-return-20d-cfab14a1a03cc63a]
- [Log Return 1D](log-return-1d-7cb66530802f3b1c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^log-return-20d-cfab14a1a03cc63a]
- [Log Return 5D](log-return-5d-f1f7413a7912a5c7.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^log-return-20d-cfab14a1a03cc63a]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^log-return-20d-cfab14a1a03cc63a]

[^log-return-20d-cfab14a1a03cc63a]: [Original features/log-return-20d.md](../../raw/log-return-20d-cfab14a1a03cc63a/features/log-return-20d.md)
<!-- END GENERATED -->

## Human notes

