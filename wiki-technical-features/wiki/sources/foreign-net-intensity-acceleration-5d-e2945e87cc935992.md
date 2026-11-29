---
type: source
title: Foreign Net Intensity Acceleration 5D — source card
description: 'Reference card for Foreign Net Intensity Acceleration 5D: definition, scale, history, availability, and interpretation.'
source_id: foreign-net-intensity-acceleration-5d-e2945e87cc935992
corpus: technical-features
original_path: features/foreign-net-intensity-acceleration-5d.md
raw_file: raw/foreign-net-intensity-acceleration-5d-e2945e87cc935992/features/foreign-net-intensity-acceleration-5d.md
content_sha256: 0675da0fe0531a41e7a7ae3a182d6ecc416b018948bb5056919ca0bbea9dde64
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
- entities/foreign-net-intensity-acceleration-5d.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-net-intensity-acceleration-5d-e2945e87cc935992
  resource: ../../raw/foreign-net-intensity-acceleration-5d-e2945e87cc935992/features/foreign-net-intensity-acceleration-5d.md
  title: features/foreign-net-intensity-acceleration-5d.md
---

# Foreign Net Intensity Acceleration 5D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Net Intensity Acceleration 5D**, in the **Foreign flow** navigation family, as: Net Intensity(t) - 2*Net Intensity(t-5) + Net Intensity(t-10)[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | ratio difference[^foreign-net-intensity-acceleration-5d-e2945e87cc935992] |
| Historical observations / parameters | 10-row second difference[^foreign-net-intensity-acceleration-5d-e2945e87cc935992] |
| Publication lag (sessions) | 1[^foreign-net-intensity-acceleration-5d-e2945e87cc935992] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]

## Interpretation notes

- This is a difference between ratio-valued quantities, not their percentage rate of change. Preserve the stated ordering of the subtraction.[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]
- This is a second difference. Its sign describes a change in net-intensity movement, not necessarily the sign of net intensity itself.[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]

## Connections

- [Foreign Net Intensity Acceleration 5D](../entities/foreign-net-intensity-acceleration-5d.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Foreign Net Intensity 1D](foreign-net-intensity-1d-359f41a12b3684b9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]
- [Foreign Net Intensity 5D](foreign-net-intensity-5d-172f9ee38a2c137f.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]
- [Foreign Net Intensity 10D](foreign-net-intensity-10d-2b818723d59fcb43.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]
- [Foreign Net Intensity EMA 5D Minus 20D](foreign-net-intensity-ema-5d-minus-20d-a40a4835f957977b.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]

[^foreign-net-intensity-acceleration-5d-e2945e87cc935992]: [Original features/foreign-net-intensity-acceleration-5d.md](../../raw/foreign-net-intensity-acceleration-5d-e2945e87cc935992/features/foreign-net-intensity-acceleration-5d.md)
<!-- END GENERATED -->

## Human notes

