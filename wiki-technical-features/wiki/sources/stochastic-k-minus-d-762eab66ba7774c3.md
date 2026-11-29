---
type: source
title: Stochastic K Minus D — source card
description: 'Reference card for Stochastic K Minus D: definition, scale, history, availability, and interpretation.'
source_id: stochastic-k-minus-d-762eab66ba7774c3
corpus: technical-features
original_path: features/stochastic-k-minus-d.md
raw_file: raw/stochastic-k-minus-d-762eab66ba7774c3/features/stochastic-k-minus-d.md
content_sha256: 9c6714da6f6db1859054718d9519147e90654ea0243d9905df09c0dcfdbdb9f1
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
- entities/stochastic-k-minus-d.md
concepts:
- concepts/stochastic-oscillator.md
sources:
- id: stochastic-k-minus-d-762eab66ba7774c3
  resource: ../../raw/stochastic-k-minus-d-762eab66ba7774c3/features/stochastic-k-minus-d.md
  title: features/stochastic-k-minus-d.md
---

# Stochastic K Minus D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Stochastic K Minus D**, in the **Stochastic oscillator** navigation family, as: K - D[^stochastic-k-minus-d-762eab66ba7774c3]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | points; K/D 0..100; J and spread may exceed that range[^stochastic-k-minus-d-762eab66ba7774c3] |
| Historical observations / parameters | 14/3/3[^stochastic-k-minus-d-762eab66ba7774c3] |
| Publication lag (sessions) | 0[^stochastic-k-minus-d-762eab66ba7774c3] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^stochastic-k-minus-d-762eab66ba7774c3]

## Interpretation notes

- Distinguish K, D, J, and K-minus-D. The catalog range for K/D does not constrain J or their spread to 0..100.[^stochastic-k-minus-d-762eab66ba7774c3]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^stochastic-k-minus-d-762eab66ba7774c3]

## Connections

- [Stochastic K Minus D](../entities/stochastic-k-minus-d.md) — canonical feature documentation.
- [Stochastic oscillator](../concepts/stochastic-oscillator.md) — family interpretation and related measurements.
- [Stochastic K Value](stochastic-k-value-20500022c94f93e0.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-k-minus-d-762eab66ba7774c3]
- [Stochastic D Value](stochastic-d-value-080a661cb5c062ba.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-k-minus-d-762eab66ba7774c3]
- [Stochastic Oscillator Oversold](stochastic-oscillator-oversold-9df7f8314c55b15d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-k-minus-d-762eab66ba7774c3]
- [Stochastic J](stochastic-j-c99d993aadb77fc5.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-k-minus-d-762eab66ba7774c3]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^stochastic-k-minus-d-762eab66ba7774c3]

[^stochastic-k-minus-d-762eab66ba7774c3]: [Original features/stochastic-k-minus-d.md](../../raw/stochastic-k-minus-d-762eab66ba7774c3/features/stochastic-k-minus-d.md)
<!-- END GENERATED -->

## Human notes

