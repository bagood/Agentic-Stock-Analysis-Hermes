---
type: source
title: Foreign Flow Price Divergence 20D — source card
description: 'Reference card for Foreign Flow Price Divergence 20D: definition, scale, history, availability, and interpretation.'
source_id: foreign-flow-price-divergence-20d-e761953c489c1777
corpus: technical-features
original_path: features/foreign-flow-price-divergence-20d.md
raw_file: raw/foreign-flow-price-divergence-20d-e761953c489c1777/features/foreign-flow-price-divergence-20d.md
content_sha256: 9865cf6ea9f5796355be13f55f363b7dea7b6543eca7303f4669453f582aaf98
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
- entities/foreign-flow-price-divergence-20d.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-flow-price-divergence-20d-e761953c489c1777
  resource: ../../raw/foreign-flow-price-divergence-20d-e761953c489c1777/features/foreign-flow-price-divergence-20d.md
  title: features/foreign-flow-price-divergence-20d.md
---

# Foreign Flow Price Divergence 20D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Flow Price Divergence 20D**, in the **Foreign flow** navigation family, as: zscore(Net Intensity 1D,20) - zscore(log return 1D,20)[^foreign-flow-price-divergence-20d-e761953c489c1777]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | standard-deviation difference[^foreign-flow-price-divergence-20d-e761953c489c1777] |
| Historical observations / parameters | 20 plus prior close[^foreign-flow-price-divergence-20d-e761953c489c1777] |
| Publication lag (sessions) | 1[^foreign-flow-price-divergence-20d-e761953c489c1777] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-flow-price-divergence-20d-e761953c489c1777]

## Interpretation notes

- Interpret the value in standardized units, not percentages. zscore uses rolling population standard deviation (ddof=0); a zero denominator produces null.[^foreign-flow-price-divergence-20d-e761953c489c1777]
- Positive means the flow z-score exceeds the return z-score; negative means the reverse. This is a standardized difference, not a return estimate.[^foreign-flow-price-divergence-20d-e761953c489c1777]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-flow-price-divergence-20d-e761953c489c1777]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-flow-price-divergence-20d-e761953c489c1777]

## Connections

- [Foreign Flow Price Divergence 20D](../entities/foreign-flow-price-divergence-20d.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Foreign Net Intensity 1D](foreign-net-intensity-1d-359f41a12b3684b9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-flow-price-divergence-20d-e761953c489c1777]
- [Log Return 1D](log-return-1d-7cb66530802f3b1c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-flow-price-divergence-20d-e761953c489c1777]
- [Foreign Flow Return Correlation 20D](foreign-flow-return-correlation-20d-c92bd2740212a53d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-flow-price-divergence-20d-e761953c489c1777]
- [Foreign Net Intensity 20D](foreign-net-intensity-20d-f6b68c8248d98872.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-flow-price-divergence-20d-e761953c489c1777]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-flow-price-divergence-20d-e761953c489c1777]

[^foreign-flow-price-divergence-20d-e761953c489c1777]: [Original features/foreign-flow-price-divergence-20d.md](../../raw/foreign-flow-price-divergence-20d-e761953c489c1777/features/foreign-flow-price-divergence-20d.md)
<!-- END GENERATED -->

## Human notes

