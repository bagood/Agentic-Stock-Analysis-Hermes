---
type: source
title: Foreign Flow Return Correlation 60D — source card
description: 'Reference card for Foreign Flow Return Correlation 60D: definition, scale, history, availability, and interpretation.'
source_id: foreign-flow-return-correlation-60d-33e69ccff4d15241
corpus: technical-features
original_path: features/foreign-flow-return-correlation-60d.md
raw_file: raw/foreign-flow-return-correlation-60d-33e69ccff4d15241/features/foreign-flow-return-correlation-60d.md
content_sha256: 1cbef95a88d293bdabeef660903ffca628172770edebb1f756ca76b24ec3e1c9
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
- entities/foreign-flow-return-correlation-60d.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-flow-return-correlation-60d-33e69ccff4d15241
  resource: ../../raw/foreign-flow-return-correlation-60d-33e69ccff4d15241/features/foreign-flow-return-correlation-60d.md
  title: features/foreign-flow-return-correlation-60d.md
---

# Foreign Flow Return Correlation 60D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Flow Return Correlation 60D**, in the **Foreign flow** navigation family, as: corr(Net Intensity 1D, log return 1D,60)[^foreign-flow-return-correlation-60d-33e69ccff4d15241]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | correlation -1..1[^foreign-flow-return-correlation-60d-33e69ccff4d15241] |
| Historical observations / parameters | 60 plus prior close[^foreign-flow-return-correlation-60d-33e69ccff4d15241] |
| Publication lag (sessions) | 1[^foreign-flow-return-correlation-60d-33e69ccff4d15241] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-flow-return-correlation-60d-33e69ccff4d15241]

## Interpretation notes

- Positive and negative values describe the sign of the historical association; zero describes no linear association in that window. Correlation does not establish causation or forecast direction.[^foreign-flow-return-correlation-60d-33e69ccff4d15241]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-flow-return-correlation-60d-33e69ccff4d15241]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-flow-return-correlation-60d-33e69ccff4d15241]

## Connections

- [Foreign Flow Return Correlation 60D](../entities/foreign-flow-return-correlation-60d.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Foreign Net Intensity 1D](foreign-net-intensity-1d-359f41a12b3684b9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-flow-return-correlation-60d-33e69ccff4d15241]
- [Log Return 1D](log-return-1d-7cb66530802f3b1c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-flow-return-correlation-60d-33e69ccff4d15241]
- [Foreign Flow Price Divergence 60D](foreign-flow-price-divergence-60d-abaadf8afa4566ff.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-flow-return-correlation-60d-33e69ccff4d15241]
- [Foreign Net Intensity 60D](foreign-net-intensity-60d-95ed27ee19be0151.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-flow-return-correlation-60d-33e69ccff4d15241]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-flow-return-correlation-60d-33e69ccff4d15241]

[^foreign-flow-return-correlation-60d-33e69ccff4d15241]: [Original features/foreign-flow-return-correlation-60d.md](../../raw/foreign-flow-return-correlation-60d-33e69ccff4d15241/features/foreign-flow-return-correlation-60d.md)
<!-- END GENERATED -->

## Human notes

