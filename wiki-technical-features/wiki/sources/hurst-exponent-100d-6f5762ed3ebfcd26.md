---
type: source
title: Hurst Exponent 100D — source card
description: 'Reference card for Hurst Exponent 100D: definition, scale, history, availability, and interpretation.'
source_id: hurst-exponent-100d-6f5762ed3ebfcd26
corpus: technical-features
original_path: features/hurst-exponent-100d.md
raw_file: raw/hurst-exponent-100d-6f5762ed3ebfcd26/features/hurst-exponent-100d.md
content_sha256: e3f17e090f702206e9ae3423dfc8b4b038f563554457becff388069e8bd783a3
created: '2026-11-14T01:54:34Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T01:59:03Z'
coverage:
  complete: true
  total_lines: 34
  ranges:
  - - 1
    - 34
limitations:
- The card contains interpretation context, not observed market-data values or a complete backend implementation.
entities:
- entities/hurst-exponent-100d.md
concepts:
- concepts/market-regime.md
sources:
- id: hurst-exponent-100d-6f5762ed3ebfcd26
  resource: ../../raw/hurst-exponent-100d-6f5762ed3ebfcd26/features/hurst-exponent-100d.md
  title: features/hurst-exponent-100d.md
---

# Hurst Exponent 100D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Hurst Exponent 100D**, in the **Market regime** navigation family, as: Estimated price-series persistence exponent[^hurst-exponent-100d-6f5762ed3ebfcd26]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | dimensionless exponent[^hurst-exponent-100d-6f5762ed3ebfcd26] |
| Historical observations / parameters | 100 trading observation(s)[^hurst-exponent-100d-6f5762ed3ebfcd26] |
| Publication lag (sessions) | 0[^hurst-exponent-100d-6f5762ed3ebfcd26] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^hurst-exponent-100d-6f5762ed3ebfcd26]

## Interpretation notes

- Use the catalog thresholds to describe the historical regime. Regime labels do not specify price direction or guarantee that the regime will persist.[^hurst-exponent-100d-6f5762ed3ebfcd26]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^hurst-exponent-100d-6f5762ed3ebfcd26]

## Connections

- [Hurst Exponent 100D](../entities/hurst-exponent-100d.md) — canonical feature documentation.
- [Market regime](../concepts/market-regime.md) — family interpretation and related measurements.
- [Regime Persistent](regime-persistent-fb1b575803eec72c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^hurst-exponent-100d-6f5762ed3ebfcd26]
- [Regime Choppy](regime-choppy-05978126988f735d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^hurst-exponent-100d-6f5762ed3ebfcd26]
- [Regime Mean Reverting](regime-mean-reverting-8fba8ed0d687df08.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^hurst-exponent-100d-6f5762ed3ebfcd26]
- [Regime Trending](regime-trending-0a88e7c9fa2f1051.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^hurst-exponent-100d-6f5762ed3ebfcd26]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^hurst-exponent-100d-6f5762ed3ebfcd26]

[^hurst-exponent-100d-6f5762ed3ebfcd26]: [Original features/hurst-exponent-100d.md](../../raw/hurst-exponent-100d-6f5762ed3ebfcd26/features/hurst-exponent-100d.md)
<!-- END GENERATED -->

## Human notes

