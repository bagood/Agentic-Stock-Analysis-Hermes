---
type: source
title: Foreign Flow Price Divergence 60D — source card
description: 'Reference card for Foreign Flow Price Divergence 60D: definition, scale, history, availability, and interpretation.'
source_id: foreign-flow-price-divergence-60d-abaadf8afa4566ff
corpus: technical-features
original_path: features/foreign-flow-price-divergence-60d.md
raw_file: raw/foreign-flow-price-divergence-60d-abaadf8afa4566ff/features/foreign-flow-price-divergence-60d.md
content_sha256: b8e370afc0efa3f6cf4a5cbc3316eb0e402eb8b478a9dbd3f1ac4f58b25a62a5
created: '2026-11-14T01:54:34Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T01:59:03Z'
coverage:
  complete: true
  total_lines: 36
  ranges:
  - - 1
    - 36
limitations:
- The card contains interpretation context, not observed market-data values or a complete backend implementation.
entities:
- entities/foreign-flow-price-divergence-60d.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-flow-price-divergence-60d-abaadf8afa4566ff
  resource: ../../raw/foreign-flow-price-divergence-60d-abaadf8afa4566ff/features/foreign-flow-price-divergence-60d.md
  title: features/foreign-flow-price-divergence-60d.md
---

# Foreign Flow Price Divergence 60D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Flow Price Divergence 60D**, in the **Foreign flow** navigation family, as: zscore(Net Intensity 1D,60) - zscore(log return 1D,60)[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | standard-deviation difference[^foreign-flow-price-divergence-60d-abaadf8afa4566ff] |
| Historical observations / parameters | 60 plus prior close[^foreign-flow-price-divergence-60d-abaadf8afa4566ff] |
| Publication lag (sessions) | 1[^foreign-flow-price-divergence-60d-abaadf8afa4566ff] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]

## Interpretation notes

- Interpret the value in standardized units, not percentages. zscore uses rolling population standard deviation (ddof=0); a zero denominator produces null.[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]
- Positive means the flow z-score exceeds the return z-score; negative means the reverse. This is a standardized difference, not a return estimate.[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]

## Connections

- [Foreign Flow Price Divergence 60D](../entities/foreign-flow-price-divergence-60d.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Foreign Net Intensity 1D](foreign-net-intensity-1d-359f41a12b3684b9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]
- [Log Return 1D](log-return-1d-7cb66530802f3b1c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]
- [Foreign Flow Return Correlation 60D](foreign-flow-return-correlation-60d-33e69ccff4d15241.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]
- [Foreign Net Intensity 60D](foreign-net-intensity-60d-95ed27ee19be0151.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]

[^foreign-flow-price-divergence-60d-abaadf8afa4566ff]: [Original features/foreign-flow-price-divergence-60d.md](../../raw/foreign-flow-price-divergence-60d-abaadf8afa4566ff/features/foreign-flow-price-divergence-60d.md)
<!-- END GENERATED -->

## Human notes

