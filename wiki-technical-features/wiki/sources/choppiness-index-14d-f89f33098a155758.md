---
type: source
title: Choppiness Index 14D — source card
description: 'Reference card for Choppiness Index 14D: definition, scale, history, availability, and interpretation.'
source_id: choppiness-index-14d-f89f33098a155758
corpus: technical-features
original_path: features/choppiness-index-14d.md
raw_file: raw/choppiness-index-14d-f89f33098a155758/features/choppiness-index-14d.md
content_sha256: 7bf5d17e50febd36f6e067e4c25a60033bdfaef1f81e50efb5f9d86da3a9f6e6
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
- entities/choppiness-index-14d.md
concepts:
- concepts/market-regime.md
sources:
- id: choppiness-index-14d-f89f33098a155758
  resource: ../../raw/choppiness-index-14d-f89f33098a155758/features/choppiness-index-14d.md
  title: features/choppiness-index-14d.md
---

# Choppiness Index 14D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Choppiness Index 14D**, in the **Market regime** navigation family, as: Choppiness index[^choppiness-index-14d-f89f33098a155758]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | index points 0..100[^choppiness-index-14d-f89f33098a155758] |
| Historical observations / parameters | 14 trading observation(s)[^choppiness-index-14d-f89f33098a155758] |
| Publication lag (sessions) | 0[^choppiness-index-14d-f89f33098a155758] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^choppiness-index-14d-f89f33098a155758]

## Interpretation notes

- Use the catalog thresholds to describe the historical regime. Regime labels do not specify price direction or guarantee that the regime will persist.[^choppiness-index-14d-f89f33098a155758]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^choppiness-index-14d-f89f33098a155758]

## Connections

- [Choppiness Index 14D](../entities/choppiness-index-14d.md) — canonical feature documentation.
- [Market regime](../concepts/market-regime.md) — family interpretation and related measurements.
- [Hurst Exponent 100D](hurst-exponent-100d-6f5762ed3ebfcd26.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^choppiness-index-14d-f89f33098a155758]
- [Regime Persistent](regime-persistent-fb1b575803eec72c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^choppiness-index-14d-f89f33098a155758]
- [Regime Choppy](regime-choppy-05978126988f735d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^choppiness-index-14d-f89f33098a155758]
- [Regime Mean Reverting](regime-mean-reverting-8fba8ed0d687df08.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^choppiness-index-14d-f89f33098a155758]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^choppiness-index-14d-f89f33098a155758]

[^choppiness-index-14d-f89f33098a155758]: [Original features/choppiness-index-14d.md](../../raw/choppiness-index-14d-f89f33098a155758/features/choppiness-index-14d.md)
<!-- END GENERATED -->

## Human notes

