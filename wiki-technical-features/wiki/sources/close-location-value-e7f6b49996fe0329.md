---
type: source
title: Close Location Value — source card
description: 'Reference card for Close Location Value: definition, scale, history, availability, and interpretation.'
source_id: close-location-value-e7f6b49996fe0329
corpus: technical-features
original_path: features/close-location-value.md
raw_file: raw/close-location-value-e7f6b49996fe0329/features/close-location-value.md
content_sha256: ae93f8085e9bb75e217d549fa8137d1411063e19873918ca5fd01e94df029264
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
- entities/close-location-value.md
concepts:
- concepts/price-returns-and-momentum.md
sources:
- id: close-location-value-e7f6b49996fe0329
  resource: ../../raw/close-location-value-e7f6b49996fe0329/features/close-location-value.md
  title: features/close-location-value.md
---

# Close Location Value — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Close Location Value**, in the **Price returns and momentum** navigation family, as: (2*Close-Low-High)/(High-Low)[^close-location-value-e7f6b49996fe0329]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | dimensionless; usually -1..1[^close-location-value-e7f6b49996fe0329] |
| Historical observations / parameters | 1 trading observation(s)[^close-location-value-e7f6b49996fe0329] |
| Publication lag (sessions) | 0[^close-location-value-e7f6b49996fe0329] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^close-location-value-e7f6b49996fe0329]

## Interpretation notes

- With a nonzero session range, +1 places Close at High, -1 at Low, and 0 at the midpoint. A zero range leaves the denominator unavailable.[^close-location-value-e7f6b49996fe0329]
- Keep historical returns, opening gaps, intraday moves, and close location separate. A historical lookback does not define a future forecast horizon.[^close-location-value-e7f6b49996fe0329]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^close-location-value-e7f6b49996fe0329]

## Connections

- [Close Location Value](../entities/close-location-value.md) — canonical feature documentation.
- [Price returns and momentum](../concepts/price-returns-and-momentum.md) — family interpretation and related measurements.
- [Log Return 10D](log-return-10d-c6b6d87cc767ee37.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^close-location-value-e7f6b49996fe0329]
- [Price Momentum 20D](price-momentum-20d-b6b17bf6b6b033cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^close-location-value-e7f6b49996fe0329]
- [Log Return 3D](log-return-3d-eea0b7c9744947a3.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^close-location-value-e7f6b49996fe0329]
- [High Low Range Percent](high-low-range-percent-29f68b32f1bf28b2.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^close-location-value-e7f6b49996fe0329]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^close-location-value-e7f6b49996fe0329]

[^close-location-value-e7f6b49996fe0329]: [Original features/close-location-value.md](../../raw/close-location-value-e7f6b49996fe0329/features/close-location-value.md)
<!-- END GENERATED -->

## Human notes

