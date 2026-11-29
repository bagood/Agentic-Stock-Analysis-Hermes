---
type: source
title: Stochastic J — source card
description: 'Reference card for Stochastic J: definition, scale, history, availability, and interpretation.'
source_id: stochastic-j-c99d993aadb77fc5
corpus: technical-features
original_path: features/stochastic-j.md
raw_file: raw/stochastic-j-c99d993aadb77fc5/features/stochastic-j.md
content_sha256: af65597999d76dd3831f2211d942ba686de5e2821ef2f12d14a30ae690e9ce07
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
- entities/stochastic-j.md
concepts:
- concepts/stochastic-oscillator.md
sources:
- id: stochastic-j-c99d993aadb77fc5
  resource: ../../raw/stochastic-j-c99d993aadb77fc5/features/stochastic-j.md
  title: features/stochastic-j.md
---

# Stochastic J — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Stochastic J**, in the **Stochastic oscillator** navigation family, as: 3*K - 2*D[^stochastic-j-c99d993aadb77fc5]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | points; K/D 0..100; J and spread may exceed that range[^stochastic-j-c99d993aadb77fc5] |
| Historical observations / parameters | 14/3/3[^stochastic-j-c99d993aadb77fc5] |
| Publication lag (sessions) | 0[^stochastic-j-c99d993aadb77fc5] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^stochastic-j-c99d993aadb77fc5]

## Interpretation notes

- Distinguish K, D, J, and K-minus-D. The catalog range for K/D does not constrain J or their spread to 0..100.[^stochastic-j-c99d993aadb77fc5]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^stochastic-j-c99d993aadb77fc5]

## Connections

- [Stochastic J](../entities/stochastic-j.md) — canonical feature documentation.
- [Stochastic oscillator](../concepts/stochastic-oscillator.md) — family interpretation and related measurements.
- [Stochastic K Value](stochastic-k-value-20500022c94f93e0.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-j-c99d993aadb77fc5]
- [Stochastic D Value](stochastic-d-value-080a661cb5c062ba.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-j-c99d993aadb77fc5]
- [Stochastic K Minus D](stochastic-k-minus-d-762eab66ba7774c3.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-j-c99d993aadb77fc5]
- [Stochastic Oscillator Oversold](stochastic-oscillator-oversold-9df7f8314c55b15d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-j-c99d993aadb77fc5]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^stochastic-j-c99d993aadb77fc5]

[^stochastic-j-c99d993aadb77fc5]: [Original features/stochastic-j.md](../../raw/stochastic-j-c99d993aadb77fc5/features/stochastic-j.md)
<!-- END GENERATED -->

## Human notes

