---
type: source
title: Low — source card
description: 'Reference card for Low: definition, scale, history, availability, and interpretation.'
source_id: low-a87335acda17fa6a
corpus: technical-features
original_path: features/low.md
raw_file: raw/low-a87335acda17fa6a/features/low.md
content_sha256: 70107330cd42fa49b1d2ec8826ebf2bb75223e33b681351000fe3f95e8315e16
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
- entities/low.md
concepts:
- concepts/raw-ohlcv.md
sources:
- id: low-a87335acda17fa6a
  resource: ../../raw/low-a87335acda17fa6a/features/low.md
  title: features/low.md
---

# Low — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Low**, in the **Raw OHLCV** navigation family, as: Raw session low[^low-a87335acda17fa6a]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | IDR per share[^low-a87335acda17fa6a] |
| Historical observations / parameters | 1 trading observation(s)[^low-a87335acda17fa6a] |
| Publication lag (sessions) | 0[^low-a87335acda17fa6a] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^low-a87335acda17fa6a]

## Interpretation notes

- Use the raw session prices and volume as observations. Their definitions alone do not establish adjustment basis or future price movement.[^low-a87335acda17fa6a]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^low-a87335acda17fa6a]

## Connections

- [Low](../entities/low.md) — canonical feature documentation.
- [Raw OHLCV](../concepts/raw-ohlcv.md) — family interpretation and related measurements.
- [Open](open-a584b301792805ee.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^low-a87335acda17fa6a]
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^low-a87335acda17fa6a]
- [Close](close-e483231851895bba.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^low-a87335acda17fa6a]
- [High](high-231f27b5cecee57f.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^low-a87335acda17fa6a]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^low-a87335acda17fa6a]

[^low-a87335acda17fa6a]: [Original features/low.md](../../raw/low-a87335acda17fa6a/features/low.md)
<!-- END GENERATED -->

## Human notes

