---
type: source
title: Foreign Net Intensity 20D — source card
description: 'Reference card for Foreign Net Intensity 20D: definition, scale, history, availability, and interpretation.'
source_id: foreign-net-intensity-20d-f6b68c8248d98872
corpus: technical-features
original_path: features/foreign-net-intensity-20d.md
raw_file: raw/foreign-net-intensity-20d-f6b68c8248d98872/features/foreign-net-intensity-20d.md
content_sha256: e14e4da64bdf3bca54de91fd399b88c46e426fb34603b6b14a19ba1057bfa971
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
- entities/foreign-net-intensity-20d.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-net-intensity-20d-f6b68c8248d98872
  resource: ../../raw/foreign-net-intensity-20d-f6b68c8248d98872/features/foreign-net-intensity-20d.md
  title: features/foreign-net-intensity-20d.md
---

# Foreign Net Intensity 20D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Net Intensity 20D**, in the **Foreign flow** navigation family, as: sum(Foreign Buy - Foreign Sell) / sum(Volume) over 20 observations[^foreign-net-intensity-20d-f6b68c8248d98872]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^foreign-net-intensity-20d-f6b68c8248d98872] |
| Historical observations / parameters | 20 trading observation(s)[^foreign-net-intensity-20d-f6b68c8248d98872] |
| Publication lag (sessions) | 1[^foreign-net-intensity-20d-f6b68c8248d98872] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-net-intensity-20d-f6b68c8248d98872]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^foreign-net-intensity-20d-f6b68c8248d98872]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-net-intensity-20d-f6b68c8248d98872]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-net-intensity-20d-f6b68c8248d98872]

## Connections

- [Foreign Net Intensity 20D](../entities/foreign-net-intensity-20d.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-intensity-20d-f6b68c8248d98872]
- [Foreign Net Intensity EMA 5D Minus 20D](foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-intensity-20d-f6b68c8248d98872]
- [Foreign Net Value Intensity 20D](foreign-net-value-intensity-20d-9ca97cbcb9689628.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-intensity-20d-f6b68c8248d98872]
- [Foreign Net Intensity 1D](foreign-net-intensity-1d-359f41a12b3684b9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-intensity-20d-f6b68c8248d98872]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-net-intensity-20d-f6b68c8248d98872]

[^foreign-net-intensity-20d-f6b68c8248d98872]: [Original features/foreign-net-intensity-20d.md](../../raw/foreign-net-intensity-20d-f6b68c8248d98872/features/foreign-net-intensity-20d.md)
<!-- END GENERATED -->

## Human notes

