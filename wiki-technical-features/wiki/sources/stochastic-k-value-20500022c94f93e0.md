---
type: source
title: Stochastic K Value — source card
description: 'Reference card for Stochastic K Value: definition, scale, history, availability, and interpretation.'
source_id: stochastic-k-value-20500022c94f93e0
corpus: technical-features
original_path: features/stochastic-k-value.md
raw_file: raw/stochastic-k-value-20500022c94f93e0/features/stochastic-k-value.md
content_sha256: 1dc3ca288e3531dfbe7e714ae39be1e6dd6a1cb5c30326d19d0723a20ab4bc63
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
- entities/stochastic-k-value.md
concepts:
- concepts/stochastic-oscillator.md
sources:
- id: stochastic-k-value-20500022c94f93e0
  resource: ../../raw/stochastic-k-value-20500022c94f93e0/features/stochastic-k-value.md
  title: features/stochastic-k-value.md
---

# Stochastic K Value — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Stochastic K Value**, in the **Stochastic oscillator** navigation family, as: Smoothed stochastic K oscillator[^stochastic-k-value-20500022c94f93e0]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | points; K/D 0..100; J and spread may exceed that range[^stochastic-k-value-20500022c94f93e0] |
| Historical observations / parameters | 14/3/3[^stochastic-k-value-20500022c94f93e0] |
| Publication lag (sessions) | 0[^stochastic-k-value-20500022c94f93e0] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^stochastic-k-value-20500022c94f93e0]

## Interpretation notes

- Distinguish K, D, J, and K-minus-D. The catalog range for K/D does not constrain J or their spread to 0..100.[^stochastic-k-value-20500022c94f93e0]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^stochastic-k-value-20500022c94f93e0]

## Connections

- [Stochastic K Value](../entities/stochastic-k-value.md) — canonical feature documentation.
- [Stochastic oscillator](../concepts/stochastic-oscillator.md) — family interpretation and related measurements.
- [Stochastic K Minus D](stochastic-k-minus-d-762eab66ba7774c3.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-k-value-20500022c94f93e0]
- [Stochastic D Value](stochastic-d-value-080a661cb5c062ba.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-k-value-20500022c94f93e0]
- [Stochastic Oscillator Oversold](stochastic-oscillator-oversold-9df7f8314c55b15d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-k-value-20500022c94f93e0]
- [Stochastic J](stochastic-j-c99d993aadb77fc5.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-k-value-20500022c94f93e0]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^stochastic-k-value-20500022c94f93e0]

[^stochastic-k-value-20500022c94f93e0]: [Original features/stochastic-k-value.md](../../raw/stochastic-k-value-20500022c94f93e0/features/stochastic-k-value.md)
<!-- END GENERATED -->

## Human notes

