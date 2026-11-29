---
type: source
title: Stochastic Oscillator Oversold — source card
description: 'Reference card for Stochastic Oscillator Oversold: definition, scale, history, availability, and interpretation.'
source_id: stochastic-oscillator-oversold-9df7f8314c55b15d
corpus: technical-features
original_path: features/stochastic-oscillator-oversold.md
raw_file: raw/stochastic-oscillator-oversold-9df7f8314c55b15d/features/stochastic-oscillator-oversold.md
content_sha256: de15bc41ea5feea9bbcd19bb6906c474bd88cd719f76187aff32604783010fca
created: '2026-11-14T01:54:34Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T01:59:03Z'
coverage:
  complete: true
  total_lines: 36
  ranges:
  - - 1
    - 36
limitations:
- The card contains interpretation context, not observed market-data values or a complete backend implementation.
entities:
- entities/stochastic-oscillator-oversold.md
concepts:
- concepts/stochastic-oscillator.md
sources:
- id: stochastic-oscillator-oversold-9df7f8314c55b15d
  resource: ../../raw/stochastic-oscillator-oversold-9df7f8314c55b15d/features/stochastic-oscillator-oversold.md
  title: features/stochastic-oscillator-oversold.md
---

# Stochastic Oscillator Oversold — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Stochastic Oscillator Oversold**, in the **Stochastic oscillator** navigation family, as: 1 when K <= 20; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^stochastic-oscillator-oversold-9df7f8314c55b15d]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^stochastic-oscillator-oversold-9df7f8314c55b15d] |
| Historical observations / parameters | 14/3/3[^stochastic-oscillator-oversold-9df7f8314c55b15d] |
| Publication lag (sessions) | 0[^stochastic-oscillator-oversold-9df7f8314c55b15d] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^stochastic-oscillator-oversold-9df7f8314c55b15d]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^stochastic-oscillator-oversold-9df7f8314c55b15d]
- The label records the stated threshold or band condition. It does not guarantee a reversal or supply a trade instruction.[^stochastic-oscillator-oversold-9df7f8314c55b15d]
- Distinguish K, D, J, and K-minus-D. The catalog range for K/D does not constrain J or their spread to 0..100.[^stochastic-oscillator-oversold-9df7f8314c55b15d]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^stochastic-oscillator-oversold-9df7f8314c55b15d]

## Connections

- [Stochastic Oscillator Oversold](../entities/stochastic-oscillator-oversold.md) — canonical feature documentation.
- [Stochastic oscillator](../concepts/stochastic-oscillator.md) — family interpretation and related measurements.
- [Stochastic K Value](stochastic-k-value-20500022c94f93e0.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-oscillator-oversold-9df7f8314c55b15d]
- [Stochastic D Value](stochastic-d-value-080a661cb5c062ba.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-oscillator-oversold-9df7f8314c55b15d]
- [Stochastic Oscillator Overbought](stochastic-oscillator-overbought-d0700d666a955c4a.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-oscillator-oversold-9df7f8314c55b15d]
- [Stochastic K Minus D](stochastic-k-minus-d-762eab66ba7774c3.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-oscillator-oversold-9df7f8314c55b15d]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^stochastic-oscillator-oversold-9df7f8314c55b15d]

[^stochastic-oscillator-oversold-9df7f8314c55b15d]: [Original features/stochastic-oscillator-oversold.md](../../raw/stochastic-oscillator-oversold-9df7f8314c55b15d/features/stochastic-oscillator-oversold.md)
<!-- END GENERATED -->

## Human notes

