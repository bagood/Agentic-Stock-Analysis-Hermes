---
type: source
title: Regime Trending — source card
description: 'Reference card for Regime Trending: definition, scale, history, availability, and interpretation.'
source_id: regime-trending-0a88e7c9fa2f1051
corpus: technical-features
original_path: features/regime-trending.md
raw_file: raw/regime-trending-0a88e7c9fa2f1051/features/regime-trending.md
content_sha256: 47b7ce26ed5f3ad96bed5933be5a360dac5c84abaeff6a5afa0af394bf14f239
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
- entities/regime-trending.md
concepts:
- concepts/market-regime.md
sources:
- id: regime-trending-0a88e7c9fa2f1051
  resource: ../../raw/regime-trending-0a88e7c9fa2f1051/features/regime-trending.md
  title: features/regime-trending.md
---

# Regime Trending — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Regime Trending**, in the **Market regime** navigation family, as: 1 when Choppiness < 38.2; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^regime-trending-0a88e7c9fa2f1051]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^regime-trending-0a88e7c9fa2f1051] |
| Historical observations / parameters | 14 trading observation(s)[^regime-trending-0a88e7c9fa2f1051] |
| Publication lag (sessions) | 0[^regime-trending-0a88e7c9fa2f1051] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^regime-trending-0a88e7c9fa2f1051]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^regime-trending-0a88e7c9fa2f1051]
- Use the catalog thresholds to describe the historical regime. Regime labels do not specify price direction or guarantee that the regime will persist.[^regime-trending-0a88e7c9fa2f1051]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^regime-trending-0a88e7c9fa2f1051]

## Connections

- [Regime Trending](../entities/regime-trending.md) — canonical feature documentation.
- [Market regime](../concepts/market-regime.md) — family interpretation and related measurements.
- [Choppiness Index 14D](choppiness-index-14d-f89f33098a155758.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^regime-trending-0a88e7c9fa2f1051]
- [Regime Choppy](regime-choppy-05978126988f735d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^regime-trending-0a88e7c9fa2f1051]
- [Regime Persistent](regime-persistent-fb1b575803eec72c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^regime-trending-0a88e7c9fa2f1051]
- [Regime Mean Reverting](regime-mean-reverting-8fba8ed0d687df08.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^regime-trending-0a88e7c9fa2f1051]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^regime-trending-0a88e7c9fa2f1051]

[^regime-trending-0a88e7c9fa2f1051]: [Original features/regime-trending.md](../../raw/regime-trending-0a88e7c9fa2f1051/features/regime-trending.md)
<!-- END GENERATED -->

## Human notes

