---
type: source
title: Stochastic Oscillator Overbought — source card
description: 'Reference card for Stochastic Oscillator Overbought: definition, scale, history, availability, and interpretation.'
source_id: stochastic-oscillator-overbought-d0700d666a955c4a
corpus: technical-features
original_path: features/stochastic-oscillator-overbought.md
raw_file: raw/stochastic-oscillator-overbought-d0700d666a955c4a/features/stochastic-oscillator-overbought.md
content_sha256: 72c83ecefb7d906a4d5f4a5a1397c1211f875bd17c9ce6f0c808656f1b0760c8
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
- entities/stochastic-oscillator-overbought.md
concepts:
- concepts/stochastic-oscillator.md
sources:
- id: stochastic-oscillator-overbought-d0700d666a955c4a
  resource: ../../raw/stochastic-oscillator-overbought-d0700d666a955c4a/features/stochastic-oscillator-overbought.md
  title: features/stochastic-oscillator-overbought.md
---

# Stochastic Oscillator Overbought — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Stochastic Oscillator Overbought**, in the **Stochastic oscillator** navigation family, as: 1 when K >= 80; 0 otherwise. Generator comparisons can yield 0 during underlying warmup.[^stochastic-oscillator-overbought-d0700d666a955c4a]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | binary 0/1[^stochastic-oscillator-overbought-d0700d666a955c4a] |
| Historical observations / parameters | 14/3/3[^stochastic-oscillator-overbought-d0700d666a955c4a] |
| Publication lag (sessions) | 0[^stochastic-oscillator-overbought-d0700d666a955c4a] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^stochastic-oscillator-overbought-d0700d666a955c4a]

## Interpretation notes

- 1 means the stated condition is active; 0 means it is not active in the emitted value. Preserve null separately. A warmup comparison may also emit 0, so 0 alone does not prove the opposite market condition.[^stochastic-oscillator-overbought-d0700d666a955c4a]
- The label records the stated threshold or band condition. It does not guarantee a reversal or supply a trade instruction.[^stochastic-oscillator-overbought-d0700d666a955c4a]
- Distinguish K, D, J, and K-minus-D. The catalog range for K/D does not constrain J or their spread to 0..100.[^stochastic-oscillator-overbought-d0700d666a955c4a]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^stochastic-oscillator-overbought-d0700d666a955c4a]

## Connections

- [Stochastic Oscillator Overbought](../entities/stochastic-oscillator-overbought.md) — canonical feature documentation.
- [Stochastic oscillator](../concepts/stochastic-oscillator.md) — family interpretation and related measurements.
- [Stochastic K Value](stochastic-k-value-20500022c94f93e0.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-oscillator-overbought-d0700d666a955c4a]
- [Stochastic D Value](stochastic-d-value-080a661cb5c062ba.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-oscillator-overbought-d0700d666a955c4a]
- [Stochastic Oscillator Oversold](stochastic-oscillator-oversold-9df7f8314c55b15d.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-oscillator-overbought-d0700d666a955c4a]
- [Stochastic K Minus D](stochastic-k-minus-d-762eab66ba7774c3.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^stochastic-oscillator-overbought-d0700d666a955c4a]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^stochastic-oscillator-overbought-d0700d666a955c4a]

[^stochastic-oscillator-overbought-d0700d666a955c4a]: [Original features/stochastic-oscillator-overbought.md](../../raw/stochastic-oscillator-overbought-d0700d666a955c4a/features/stochastic-oscillator-overbought.md)
<!-- END GENERATED -->

## Human notes

