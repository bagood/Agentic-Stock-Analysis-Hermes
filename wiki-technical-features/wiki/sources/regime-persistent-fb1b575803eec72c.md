---
type: source
title: Regime Persistent — source card
description: 'Reference card for Regime Persistent: definition, scale, history, availability, and interpretation.'
source_id: regime-persistent-fb1b575803eec72c
corpus: technical-features
original_path: features/regime-persistent.md
raw_file: raw/regime-persistent-fb1b575803eec72c/features/regime-persistent.md
content_sha256: 9f144800726cc1602d6550519cf14843bddc9064efa4d60d6754fe78755ddcf1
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
- entities/regime-persistent.md
concepts:
- concepts/market-regime.md
sources:
- id: regime-persistent-fb1b575803eec72c
  resource: ../../raw/regime-persistent-fb1b575803eec72c/features/regime-persistent.md
  title: features/regime-persistent.md
---

# Regime Persistent — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Regime Persistent**, in the **Market regime** navigation family, as: 1 when Hurst > 0.55; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^regime-persistent-fb1b575803eec72c]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^regime-persistent-fb1b575803eec72c] |
| Historical observations / parameters | 100 trading observation(s)[^regime-persistent-fb1b575803eec72c] |
| Publication lag (sessions) | 0[^regime-persistent-fb1b575803eec72c] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^regime-persistent-fb1b575803eec72c]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^regime-persistent-fb1b575803eec72c]
- Use the catalog thresholds to describe the historical regime. Regime labels do not specify price direction or guarantee that the regime will persist.[^regime-persistent-fb1b575803eec72c]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^regime-persistent-fb1b575803eec72c]

## Connections

- [Regime Persistent](../entities/regime-persistent.md) — canonical feature documentation.
- [Market regime](../concepts/market-regime.md) — family interpretation and related measurements.
- [Hurst Exponent 100D](hurst-exponent-100d-6f5762ed3ebfcd26.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^regime-persistent-fb1b575803eec72c]
- [Regime Mean Reverting](regime-mean-reverting-8fba8ed0d687df08.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^regime-persistent-fb1b575803eec72c]
- [Regime Choppy](regime-choppy-05978126988f735d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^regime-persistent-fb1b575803eec72c]
- [Regime Trending](regime-trending-0a88e7c9fa2f1051.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^regime-persistent-fb1b575803eec72c]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^regime-persistent-fb1b575803eec72c]

[^regime-persistent-fb1b575803eec72c]: [Original features/regime-persistent.md](../../raw/regime-persistent-fb1b575803eec72c/features/regime-persistent.md)
<!-- END GENERATED -->

## Human notes

