---
type: source
title: Dollar Volume Ratio 20D — source card
description: 'Reference card for Dollar Volume Ratio 20D: definition, scale, history, availability, and interpretation.'
source_id: dollar-volume-ratio-20d-7d0cc0bf704800f4
corpus: technical-features
original_path: features/dollar-volume-ratio-20d.md
raw_file: raw/dollar-volume-ratio-20d-7d0cc0bf704800f4/features/dollar-volume-ratio-20d.md
content_sha256: 736fd8cae096df5d7327b4bc18f76b87162570d43607ea278b0a6f27cc8f17ec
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
- entities/dollar-volume-ratio-20d.md
concepts:
- concepts/volume-activity.md
sources:
- id: dollar-volume-ratio-20d-7d0cc0bf704800f4
  resource: ../../raw/dollar-volume-ratio-20d-7d0cc0bf704800f4/features/dollar-volume-ratio-20d.md
  title: features/dollar-volume-ratio-20d.md
---

# Dollar Volume Ratio 20D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Dollar Volume Ratio 20D**, in the **Volume activity** navigation family, as: Close*Volume / mean(Close*Volume,20); local IDR traded-value proxy despite name[^dollar-volume-ratio-20d-7d0cc0bf704800f4]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | dimensionless ratio[^dollar-volume-ratio-20d-7d0cc0bf704800f4] |
| Historical observations / parameters | 20 trading observation(s)[^dollar-volume-ratio-20d-7d0cc0bf704800f4] |
| Publication lag (sessions) | 0[^dollar-volume-ratio-20d-7d0cc0bf704800f4] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]

## Interpretation notes

- Interpret the ratio using its stated numerator and denominator. A value of 1 is equality of those quantities, not automatically a neutral market signal.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]
- Despite its name, the numerator is a local IDR traded-value proxy. Do not treat it as USD volume or apply currency conversion from the name.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]
- Distinguish volume levels relative to history, volume changes, and return/volume relationships. Elevated activity alone does not specify price direction.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]

## Connections

- [Dollar Volume Ratio 20D](../entities/dollar-volume-ratio-20d.md) — canonical feature documentation.
- [Volume activity](../concepts/volume-activity.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^dollar-volume-ratio-20d-7d0cc0bf704800f4]
- [Volume Ratio 20D](volume-ratio-20d-942e0d7ead3779d9.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^dollar-volume-ratio-20d-7d0cc0bf704800f4]
- [Up Volume Share 20D](up-volume-share-20d-fc89bd6456b20391.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^dollar-volume-ratio-20d-7d0cc0bf704800f4]
- [Price Volume Divergence 20D](price-volume-divergence-20d-479884a35beae7b4.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^dollar-volume-ratio-20d-7d0cc0bf704800f4]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^dollar-volume-ratio-20d-7d0cc0bf704800f4]

[^dollar-volume-ratio-20d-7d0cc0bf704800f4]: [Original features/dollar-volume-ratio-20d.md](../../raw/dollar-volume-ratio-20d-7d0cc0bf704800f4/features/dollar-volume-ratio-20d.md)
<!-- END GENERATED -->

## Human notes

