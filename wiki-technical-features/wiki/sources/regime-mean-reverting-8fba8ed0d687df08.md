---
type: source
title: Regime Mean Reverting — source card
description: 'Reference card for Regime Mean Reverting: definition, scale, history, availability, and interpretation.'
source_id: regime-mean-reverting-8fba8ed0d687df08
corpus: technical-features
original_path: features/regime-mean-reverting.md
raw_file: raw/regime-mean-reverting-8fba8ed0d687df08/features/regime-mean-reverting.md
content_sha256: ea9593aa8dc2ad001f715ba9821edb5acdfcf9162bacad86d7a936f943570bca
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
- entities/regime-mean-reverting.md
concepts:
- concepts/market-regime.md
sources:
- id: regime-mean-reverting-8fba8ed0d687df08
  resource: ../../raw/regime-mean-reverting-8fba8ed0d687df08/features/regime-mean-reverting.md
  title: features/regime-mean-reverting.md
---

# Regime Mean Reverting — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Regime Mean Reverting**, in the **Market regime** navigation family, as: 1 when Hurst < 0.45; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^regime-mean-reverting-8fba8ed0d687df08]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^regime-mean-reverting-8fba8ed0d687df08] |
| Historical observations / parameters | 100 trading observation(s)[^regime-mean-reverting-8fba8ed0d687df08] |
| Publication lag (sessions) | 0[^regime-mean-reverting-8fba8ed0d687df08] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^regime-mean-reverting-8fba8ed0d687df08]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^regime-mean-reverting-8fba8ed0d687df08]
- Use the catalog thresholds to describe the historical regime. Regime labels do not specify price direction or guarantee that the regime will persist.[^regime-mean-reverting-8fba8ed0d687df08]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^regime-mean-reverting-8fba8ed0d687df08]

## Connections

- [Regime Mean Reverting](../entities/regime-mean-reverting.md) — canonical feature documentation.
- [Market regime](../concepts/market-regime.md) — family interpretation and related measurements.
- [Hurst Exponent 100D](hurst-exponent-100d-6f5762ed3ebfcd26.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^regime-mean-reverting-8fba8ed0d687df08]
- [Regime Persistent](regime-persistent-fb1b575803eec72c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^regime-mean-reverting-8fba8ed0d687df08]
- [Regime Choppy](regime-choppy-05978126988f735d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^regime-mean-reverting-8fba8ed0d687df08]
- [Regime Trending](regime-trending-0a88e7c9fa2f1051.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^regime-mean-reverting-8fba8ed0d687df08]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^regime-mean-reverting-8fba8ed0d687df08]

[^regime-mean-reverting-8fba8ed0d687df08]: [Original features/regime-mean-reverting.md](../../raw/regime-mean-reverting-8fba8ed0d687df08/features/regime-mean-reverting.md)
<!-- END GENERATED -->

## Human notes

