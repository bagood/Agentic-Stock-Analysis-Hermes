---
type: source
title: Up Volume Share 20D — source card
description: 'Reference card for Up Volume Share 20D: definition, scale, history, availability, and interpretation.'
source_id: up-volume-share-20d-fc89bd6456b20391
corpus: technical-features
original_path: features/up-volume-share-20d.md
raw_file: raw/up-volume-share-20d-fc89bd6456b20391/features/up-volume-share-20d.md
content_sha256: 3da85dbcc9508f7b62c4951cac4435990dd41fc921b91b8dc38358dff5834be3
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
- entities/up-volume-share-20d.md
concepts:
- concepts/volume-activity.md
sources:
- id: up-volume-share-20d-fc89bd6456b20391
  resource: ../../raw/up-volume-share-20d-fc89bd6456b20391/features/up-volume-share-20d.md
  title: features/up-volume-share-20d.md
---

# Up Volume Share 20D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Up Volume Share 20D**, in the **Volume activity** navigation family, as: sum(Volume where Close > previous Close,20) / sum(Volume,20)[^up-volume-share-20d-fc89bd6456b20391]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | fraction 0..1[^up-volume-share-20d-fc89bd6456b20391] |
| Historical observations / parameters | 20 plus prior close[^up-volume-share-20d-fc89bd6456b20391] |
| Publication lag (sessions) | 0[^up-volume-share-20d-fc89bd6456b20391] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^up-volume-share-20d-fc89bd6456b20391]

## Interpretation notes

- Read 0.60 as a 60% share. Keep the definition’s basis: a share of days and a share of volume are different measures.[^up-volume-share-20d-fc89bd6456b20391]
- Distinguish volume levels relative to history, volume changes, and return/volume relationships. Elevated activity alone does not specify price direction.[^up-volume-share-20d-fc89bd6456b20391]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^up-volume-share-20d-fc89bd6456b20391]

## Connections

- [Up Volume Share 20D](../entities/up-volume-share-20d.md) — canonical feature documentation.
- [Volume activity](../concepts/volume-activity.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^up-volume-share-20d-fc89bd6456b20391]
- [Price Volume Divergence 20D](price-volume-divergence-20d-479884a35beae7b4.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^up-volume-share-20d-fc89bd6456b20391]
- [Dollar Volume Ratio 20D](dollar-volume-ratio-20d-7d0cc0bf704800f4.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^up-volume-share-20d-fc89bd6456b20391]
- [Return Volume Correlation 20D](return-volume-correlation-20d-8d61638a384656e3.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^up-volume-share-20d-fc89bd6456b20391]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^up-volume-share-20d-fc89bd6456b20391]

[^up-volume-share-20d-fc89bd6456b20391]: [Original features/up-volume-share-20d.md](../../raw/up-volume-share-20d-fc89bd6456b20391/features/up-volume-share-20d.md)
<!-- END GENERATED -->

## Human notes

