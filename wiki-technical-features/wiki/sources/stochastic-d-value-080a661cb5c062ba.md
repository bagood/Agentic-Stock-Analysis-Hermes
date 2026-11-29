---
type: source
title: Stochastic D Value — source card
description: 'Reference card for Stochastic D Value: definition, scale, history, availability, and interpretation.'
source_id: stochastic-d-value-080a661cb5c062ba
corpus: technical-features
original_path: features/stochastic-d-value.md
raw_file: raw/stochastic-d-value-080a661cb5c062ba/features/stochastic-d-value.md
content_sha256: 041776d32571555adf7d0b8160ed815b5404f38b3e4f7d43d2c6de3e7a3bb6a7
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
- entities/stochastic-d-value.md
concepts:
- concepts/stochastic-oscillator.md
sources:
- id: stochastic-d-value-080a661cb5c062ba
  resource: ../../raw/stochastic-d-value-080a661cb5c062ba/features/stochastic-d-value.md
  title: features/stochastic-d-value.md
---

# Stochastic D Value — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Stochastic D Value**, in the **Stochastic oscillator** navigation family, as: Stochastic D signal[^stochastic-d-value-080a661cb5c062ba]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | points; K/D 0..100; J and spread may exceed that range[^stochastic-d-value-080a661cb5c062ba] |
| Historical observations / parameters | 14/3/3[^stochastic-d-value-080a661cb5c062ba] |
| Publication lag (sessions) | 0[^stochastic-d-value-080a661cb5c062ba] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^stochastic-d-value-080a661cb5c062ba]

## Interpretation notes

- Distinguish K, D, J, and K-minus-D. The catalog range for K/D does not constrain J or their spread to 0..100.[^stochastic-d-value-080a661cb5c062ba]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^stochastic-d-value-080a661cb5c062ba]

## Connections

- [Stochastic D Value](../entities/stochastic-d-value.md) — canonical feature documentation.
- [Stochastic oscillator](../concepts/stochastic-oscillator.md) — family interpretation and related measurements.
- [Stochastic K Minus D](stochastic-k-minus-d-762eab66ba7774c3.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-d-value-080a661cb5c062ba]
- [Stochastic K Value](stochastic-k-value-20500022c94f93e0.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-d-value-080a661cb5c062ba]
- [Stochastic Oscillator Oversold](stochastic-oscillator-oversold-9df7f8314c55b15d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-d-value-080a661cb5c062ba]
- [Stochastic J](stochastic-j-c99d993aadb77fc5.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-d-value-080a661cb5c062ba]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^stochastic-d-value-080a661cb5c062ba]

[^stochastic-d-value-080a661cb5c062ba]: [Original features/stochastic-d-value.md](../../raw/stochastic-d-value-080a661cb5c062ba/features/stochastic-d-value.md)
<!-- END GENERATED -->

## Human notes

