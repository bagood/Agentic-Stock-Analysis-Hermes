---
type: source
title: Foreign Net Intensity EMA 5D Minus 20D — source card
description: 'Reference card for Foreign Net Intensity EMA 5D Minus 20D: definition, scale, history, availability, and interpretation.'
source_id: foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b
corpus: technical-features
original_path: features/foreign-net-intensity-ema-5d-minus-20d.md
raw_file: raw/foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b/features/foreign-net-intensity-ema-5d-minus-20d.md
content_sha256: acdfc36faa49eaca13bd1cea1bd26e04ad885e5d0ef067d930762b41f245191b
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
- entities/foreign-net-intensity-ema-5d-minus-20d.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b
  resource: ../../raw/foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b/features/foreign-net-intensity-ema-5d-minus-20d.md
  title: features/foreign-net-intensity-ema-5d-minus-20d.md
---

# Foreign Net Intensity EMA 5D Minus 20D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Net Intensity EMA 5D Minus 20D**, in the **Foreign flow** navigation family, as: EMA5(Net Intensity 1D) - EMA20(Net Intensity 1D)[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | ratio difference[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b] |
| Historical observations / parameters | 5/20 EMA; recursive history[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b] |
| Publication lag (sessions) | 1[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]

## Interpretation notes

- This is a difference between ratio-valued quantities, not their percentage rate of change. Preserve the stated ordering of the subtraction.[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]

## Connections

- [Foreign Net Intensity EMA 5D Minus 20D](../entities/foreign-net-intensity-ema-5d-minus-20d.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Foreign Net Intensity 1D](foreign-net-intensity-1d-359f41a12b3684b9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]
- [Foreign Net Intensity 5D](foreign-net-intensity-5d-172f9ee38a2c137f.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]
- [Foreign Net Intensity 20D](foreign-net-intensity-20d-f6b68c8248d98872.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]
- [Foreign Net Intensity Acceleration 5D](foreign-net-intensity-acceleration-5d-e2945e87cc935992.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]

[^foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b]: [Original features/foreign-net-intensity-ema-5d-minus-20d.md](../../raw/foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b/features/foreign-net-intensity-ema-5d-minus-20d.md)
<!-- END GENERATED -->

## Human notes

