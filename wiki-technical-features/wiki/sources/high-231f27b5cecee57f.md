---
type: source
title: High — source card
description: 'Reference card for High: definition, scale, history, availability, and interpretation.'
source_id: high-231f27b5cecee57f
corpus: technical-features
original_path: features/high.md
raw_file: raw/high-231f27b5cecee57f/features/high.md
content_sha256: bb49b3c3114f21bca4d889313910252e4df5162c8f5fe98adb240eda439293ba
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
- entities/high.md
concepts:
- concepts/raw-ohlcv.md
sources:
- id: high-231f27b5cecee57f
  resource: ../../raw/high-231f27b5cecee57f/features/high.md
  title: features/high.md
---

# High — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **High**, in the **Raw OHLCV** navigation family, as: Raw session high[^high-231f27b5cecee57f]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | IDR per share[^high-231f27b5cecee57f] |
| Historical observations / parameters | 1 trading observation(s)[^high-231f27b5cecee57f] |
| Publication lag (sessions) | 0[^high-231f27b5cecee57f] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^high-231f27b5cecee57f]

## Interpretation notes

- Use the raw session prices and volume as observations. Their definitions alone do not establish adjustment basis or future price movement.[^high-231f27b5cecee57f]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^high-231f27b5cecee57f]

## Connections

- [High](../entities/high.md) — canonical feature documentation.
- [Raw OHLCV](../concepts/raw-ohlcv.md) — family interpretation and related measurements.
- [Open](open-a584b301792805ee.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^high-231f27b5cecee57f]
- [Low](low-a87335acda17fa6a.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^high-231f27b5cecee57f]
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^high-231f27b5cecee57f]
- [Close](close-e483231851895bba.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^high-231f27b5cecee57f]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^high-231f27b5cecee57f]

[^high-231f27b5cecee57f]: [Original features/high.md](../../raw/high-231f27b5cecee57f/features/high.md)
<!-- END GENERATED -->

## Human notes

