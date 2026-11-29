---
type: source
title: Foreign Flow Return Correlation 20D — source card
description: 'Reference card for Foreign Flow Return Correlation 20D: definition, scale, history, availability, and interpretation.'
source_id: foreign-flow-return-correlation-20d-c92bd2740212a53d
corpus: technical-features
original_path: features/foreign-flow-return-correlation-20d.md
raw_file: raw/foreign-flow-return-correlation-20d-c92bd2740212a53d/features/foreign-flow-return-correlation-20d.md
content_sha256: 8a3e6d0a3a6583ebced9e43b83d431feffdd6bb06b43b51f91546319039faa82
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
- entities/foreign-flow-return-correlation-20d.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-flow-return-correlation-20d-c92bd2740212a53d
  resource: ../../raw/foreign-flow-return-correlation-20d-c92bd2740212a53d/features/foreign-flow-return-correlation-20d.md
  title: features/foreign-flow-return-correlation-20d.md
---

# Foreign Flow Return Correlation 20D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Flow Return Correlation 20D**, in the **Foreign flow** navigation family, as: corr(Net Intensity 1D, log return 1D,20)[^foreign-flow-return-correlation-20d-c92bd2740212a53d]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | correlation -1..1[^foreign-flow-return-correlation-20d-c92bd2740212a53d] |
| Historical observations / parameters | 20 plus prior close[^foreign-flow-return-correlation-20d-c92bd2740212a53d] |
| Publication lag (sessions) | 1[^foreign-flow-return-correlation-20d-c92bd2740212a53d] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-flow-return-correlation-20d-c92bd2740212a53d]

## Interpretation notes

- Positive and negative values describe the sign of the historical association; zero describes no linear association in that window. Correlation does not establish causation or forecast direction.[^foreign-flow-return-correlation-20d-c92bd2740212a53d]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-flow-return-correlation-20d-c92bd2740212a53d]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-flow-return-correlation-20d-c92bd2740212a53d]

## Connections

- [Foreign Flow Return Correlation 20D](../entities/foreign-flow-return-correlation-20d.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Foreign Net Intensity 1D](foreign-net-intensity-1d-359f41a12b3684b9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-flow-return-correlation-20d-c92bd2740212a53d]
- [Log Return 1D](log-return-1d-7cb66530802f3b1c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-flow-return-correlation-20d-c92bd2740212a53d]
- [Foreign Flow Price Divergence 20D](foreign-flow-price-divergence-20d-e761953c489c1777.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-flow-return-correlation-20d-c92bd2740212a53d]
- [Foreign Net Intensity 20D](foreign-net-intensity-20d-f6b68c8248d98872.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-flow-return-correlation-20d-c92bd2740212a53d]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-flow-return-correlation-20d-c92bd2740212a53d]

[^foreign-flow-return-correlation-20d-c92bd2740212a53d]: [Original features/foreign-flow-return-correlation-20d.md](../../raw/foreign-flow-return-correlation-20d-c92bd2740212a53d/features/foreign-flow-return-correlation-20d.md)
<!-- END GENERATED -->

## Human notes

