---
type: source
title: Volume ZScore 60D — source card
description: 'Reference card for Volume ZScore 60D: definition, scale, history, availability, and interpretation.'
source_id: volume-zscore-60d-ce10f581504fc905
corpus: technical-features
original_path: features/volume-zscore-60d.md
raw_file: raw/volume-zscore-60d-ce10f581504fc905/features/volume-zscore-60d.md
content_sha256: a233debfdeea039cc14e7e9e2f7e298f11214d87987abf9ed1243908def2e478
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
- entities/volume-zscore-60d.md
concepts:
- concepts/volume-activity.md
sources:
- id: volume-zscore-60d-ce10f581504fc905
  resource: ../../raw/volume-zscore-60d-ce10f581504fc905/features/volume-zscore-60d.md
  title: features/volume-zscore-60d.md
---

# Volume ZScore 60D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Volume ZScore 60D**, in the **Volume activity** navigation family, as: zscore(Volume,60)[^volume-zscore-60d-ce10f581504fc905]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | standard deviations[^volume-zscore-60d-ce10f581504fc905] |
| Historical observations / parameters | 60 trading observation(s)[^volume-zscore-60d-ce10f581504fc905] |
| Publication lag (sessions) | 0[^volume-zscore-60d-ce10f581504fc905] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^volume-zscore-60d-ce10f581504fc905]

## Interpretation notes

- Interpret the value in standardized units, not percentages. zscore uses rolling population standard deviation (ddof=0); a zero denominator produces null.[^volume-zscore-60d-ce10f581504fc905]
- Distinguish volume levels relative to history, volume changes, and return/volume relationships. Elevated activity alone does not specify price direction.[^volume-zscore-60d-ce10f581504fc905]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^volume-zscore-60d-ce10f581504fc905]

## Connections

- [Volume ZScore 60D](../entities/volume-zscore-60d.md) — canonical feature documentation.
- [Volume activity](../concepts/volume-activity.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volume-zscore-60d-ce10f581504fc905]
- [Volume ZScore 20D](volume-zscore-20d-e673609330670838.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volume-zscore-60d-ce10f581504fc905]
- [Return Volume Correlation 60D](return-volume-correlation-60d-901b1cfd2fd2789b.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volume-zscore-60d-ce10f581504fc905]
- [Volume Change 1D](volume-change-1d-698355a5148f6480.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volume-zscore-60d-ce10f581504fc905]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^volume-zscore-60d-ce10f581504fc905]

[^volume-zscore-60d-ce10f581504fc905]: [Original features/volume-zscore-60d.md](../../raw/volume-zscore-60d-ce10f581504fc905/features/volume-zscore-60d.md)
<!-- END GENERATED -->

## Human notes

