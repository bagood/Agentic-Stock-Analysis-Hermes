---
type: source
title: Volume Ratio 20D — source card
description: 'Reference card for Volume Ratio 20D: definition, scale, history, availability, and interpretation.'
source_id: volume-ratio-20d-942e0d7ead3779d9
corpus: technical-features
original_path: features/volume-ratio-20d.md
raw_file: raw/volume-ratio-20d-942e0d7ead3779d9/features/volume-ratio-20d.md
content_sha256: 714b09a7dc28194ef1dcf2c66913d3a1e17316c8062a48cecf35bcefd8677ea8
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
- entities/volume-ratio-20d.md
concepts:
- concepts/volume-activity.md
sources:
- id: volume-ratio-20d-942e0d7ead3779d9
  resource: ../../raw/volume-ratio-20d-942e0d7ead3779d9/features/volume-ratio-20d.md
  title: features/volume-ratio-20d.md
---

# Volume Ratio 20D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Volume Ratio 20D**, in the **Volume activity** navigation family, as: Volume / mean(Volume,20)[^volume-ratio-20d-942e0d7ead3779d9]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | dimensionless ratio[^volume-ratio-20d-942e0d7ead3779d9] |
| Historical observations / parameters | 20 trading observation(s)[^volume-ratio-20d-942e0d7ead3779d9] |
| Publication lag (sessions) | 0[^volume-ratio-20d-942e0d7ead3779d9] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^volume-ratio-20d-942e0d7ead3779d9]

## Interpretation notes

- Interpret the ratio using its stated numerator and denominator. A value of 1 is equality of those quantities, not automatically a neutral market signal.[^volume-ratio-20d-942e0d7ead3779d9]
- Distinguish volume levels relative to history, volume changes, and return/volume relationships. Elevated activity alone does not specify price direction.[^volume-ratio-20d-942e0d7ead3779d9]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^volume-ratio-20d-942e0d7ead3779d9]

## Connections

- [Volume Ratio 20D](../entities/volume-ratio-20d.md) — canonical feature documentation.
- [Volume activity](../concepts/volume-activity.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volume-ratio-20d-942e0d7ead3779d9]
- [Dollar Volume Ratio 20D](dollar-volume-ratio-20d-7d0cc0bf704800f4.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volume-ratio-20d-942e0d7ead3779d9]
- [Up Volume Share 20D](up-volume-share-20d-fc89bd6456b20391.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volume-ratio-20d-942e0d7ead3779d9]
- [Price Volume Divergence 20D](price-volume-divergence-20d-479884a35beae7b4.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volume-ratio-20d-942e0d7ead3779d9]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^volume-ratio-20d-942e0d7ead3779d9]

[^volume-ratio-20d-942e0d7ead3779d9]: [Original features/volume-ratio-20d.md](../../raw/volume-ratio-20d-942e0d7ead3779d9/features/volume-ratio-20d.md)
<!-- END GENERATED -->

## Human notes

