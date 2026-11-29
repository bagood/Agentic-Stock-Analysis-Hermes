---
type: source
title: Foreign Net Intensity 10D — source card
description: 'Reference card for Foreign Net Intensity 10D: definition, scale, history, availability, and interpretation.'
source_id: foreign-net-intensity-10d-2b818723d59fcb43
corpus: technical-features
original_path: features/foreign-net-intensity-10d.md
raw_file: raw/foreign-net-intensity-10d-2b818723d59fcb43/features/foreign-net-intensity-10d.md
content_sha256: 903a6f71c94df02b567e609a86af6858da80b4a33b980dba469e4a5b25a271cd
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
- entities/foreign-net-intensity-10d.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-net-intensity-10d-2b818723d59fcb43
  resource: ../../raw/foreign-net-intensity-10d-2b818723d59fcb43/features/foreign-net-intensity-10d.md
  title: features/foreign-net-intensity-10d.md
---

# Foreign Net Intensity 10D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Net Intensity 10D**, in the **Foreign flow** navigation family, as: sum(Foreign Buy - Foreign Sell) / sum(Volume) over 10 observations[^foreign-net-intensity-10d-2b818723d59fcb43]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^foreign-net-intensity-10d-2b818723d59fcb43] |
| Historical observations / parameters | 10 trading observation(s)[^foreign-net-intensity-10d-2b818723d59fcb43] |
| Publication lag (sessions) | 1[^foreign-net-intensity-10d-2b818723d59fcb43] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-net-intensity-10d-2b818723d59fcb43]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^foreign-net-intensity-10d-2b818723d59fcb43]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-net-intensity-10d-2b818723d59fcb43]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-net-intensity-10d-2b818723d59fcb43]

## Connections

- [Foreign Net Intensity 10D](../entities/foreign-net-intensity-10d.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-intensity-10d-2b818723d59fcb43]
- [Foreign Net Value Intensity 10D](foreign-net-value-intensity-10d-f74accb807f7c530.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-intensity-10d-2b818723d59fcb43]
- [Foreign Net Intensity 1D](foreign-net-intensity-1d-359f41a12b3684b9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-intensity-10d-2b818723d59fcb43]
- [Foreign Net Intensity Acceleration 5D](foreign-net-intensity-acceleration-5d-e2945e87cc935992.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-intensity-10d-2b818723d59fcb43]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-net-intensity-10d-2b818723d59fcb43]

[^foreign-net-intensity-10d-2b818723d59fcb43]: [Original features/foreign-net-intensity-10d.md](../../raw/foreign-net-intensity-10d-2b818723d59fcb43/features/foreign-net-intensity-10d.md)
<!-- END GENERATED -->

## Human notes

