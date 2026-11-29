---
type: source
title: Volume — source card
description: 'Reference card for Volume: definition, scale, history, availability, and interpretation.'
source_id: volume-2680fdb2783b68cc
corpus: technical-features
original_path: features/volume.md
raw_file: raw/volume-2680fdb2783b68cc/features/volume.md
content_sha256: de6126f854a2f85c12fc073fbb00e0ebc11a77d27a92553277c36ebf80aa63f6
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
- entities/volume.md
concepts:
- concepts/raw-ohlcv.md
sources:
- id: volume-2680fdb2783b68cc
  resource: ../../raw/volume-2680fdb2783b68cc/features/volume.md
  title: features/volume.md
---

# Volume — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Volume**, in the **Raw OHLCV** navigation family, as: Raw session volume[^volume-2680fdb2783b68cc]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | shares[^volume-2680fdb2783b68cc] |
| Historical observations / parameters | 1 trading observation(s)[^volume-2680fdb2783b68cc] |
| Publication lag (sessions) | 0[^volume-2680fdb2783b68cc] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^volume-2680fdb2783b68cc]

## Interpretation notes

- Use the raw session prices and volume as observations. Their definitions alone do not establish adjustment basis or future price movement.[^volume-2680fdb2783b68cc]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^volume-2680fdb2783b68cc]

## Connections

- [Volume](../entities/volume.md) — canonical feature documentation.
- [Raw OHLCV](../concepts/raw-ohlcv.md) — family interpretation and related measurements.
- [Open](open-a584b301792805ee.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volume-2680fdb2783b68cc]
- [Low](low-a87335acda17fa6a.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volume-2680fdb2783b68cc]
- [Close](close-e483231851895bba.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volume-2680fdb2783b68cc]
- [High](high-231f27b5cecee57f.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volume-2680fdb2783b68cc]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^volume-2680fdb2783b68cc]

[^volume-2680fdb2783b68cc]: [Original features/volume.md](../../raw/volume-2680fdb2783b68cc/features/volume.md)
<!-- END GENERATED -->

## Human notes

