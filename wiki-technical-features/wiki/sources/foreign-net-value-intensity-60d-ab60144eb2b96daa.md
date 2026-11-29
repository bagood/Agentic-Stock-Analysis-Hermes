---
type: source
title: Foreign Net Value Intensity 60D — source card
description: 'Reference card for Foreign Net Value Intensity 60D: definition, scale, history, availability, and interpretation.'
source_id: foreign-net-value-intensity-60d-ab60144eb2b96daa
corpus: technical-features
original_path: features/foreign-net-value-intensity-60d.md
raw_file: raw/foreign-net-value-intensity-60d-ab60144eb2b96daa/features/foreign-net-value-intensity-60d.md
content_sha256: 944c5c0ecc022722d7c119972ea210544205bf8c6c21f7e9e2945cb7adf13cb3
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
- entities/foreign-net-value-intensity-60d.md
concepts:
- concepts/foreign-flow.md
sources:
- id: foreign-net-value-intensity-60d-ab60144eb2b96daa
  resource: ../../raw/foreign-net-value-intensity-60d-ab60144eb2b96daa/features/foreign-net-value-intensity-60d.md
  title: features/foreign-net-value-intensity-60d.md
---

# Foreign Net Value Intensity 60D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Foreign Net Value Intensity 60D**, in the **Foreign flow** navigation family, as: sum(typical_price*(Foreign Buy-Foreign Sell),60) / sum(typical_price*Volume,60)[^foreign-net-value-intensity-60d-ab60144eb2b96daa]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^foreign-net-value-intensity-60d-ab60144eb2b96daa] |
| Historical observations / parameters | 60 trading observation(s)[^foreign-net-value-intensity-60d-ab60144eb2b96daa] |
| Publication lag (sessions) | 1[^foreign-net-value-intensity-60d-ab60144eb2b96daa] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]
- typical_price = (High + Low + Close) / 3. Preserve that price basis where it appears in the definition.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]
- Keep net buying/selling, participation, accumulation-day share, and flow/price relationships separate. Compare horizons without counting overlapping windows as independent evidence.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]
- The catalog default shifts the entire generated result by 1 trading session, including combined flow/price features. The supplied pipeline output is already lagged; do not shift it again. Explicit metadata for a custom lag takes precedence.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]

## Connections

- [Foreign Net Value Intensity 60D](../entities/foreign-net-value-intensity-60d.md) — canonical feature documentation.
- [Foreign flow](../concepts/foreign-flow.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-value-intensity-60d-ab60144eb2b96daa]
- [Foreign Net Value Intensity 10D](foreign-net-value-intensity-10d-f74accb807f7c530.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-value-intensity-60d-ab60144eb2b96daa]
- [Foreign Net Value Intensity 5D](foreign-net-value-intensity-5d-bc1d1020b7953ddb.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-value-intensity-60d-ab60144eb2b96daa]
- [Foreign Net Value Intensity 20D](foreign-net-value-intensity-20d-9ca97cbcb9689628.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^foreign-net-value-intensity-60d-ab60144eb2b96daa]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^foreign-net-value-intensity-60d-ab60144eb2b96daa]

[^foreign-net-value-intensity-60d-ab60144eb2b96daa]: [Original features/foreign-net-value-intensity-60d.md](../../raw/foreign-net-value-intensity-60d-ab60144eb2b96daa/features/foreign-net-value-intensity-60d.md)
<!-- END GENERATED -->

## Human notes

