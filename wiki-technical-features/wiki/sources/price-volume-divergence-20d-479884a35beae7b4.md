---
type: source
title: Price Volume Divergence 20D — source card
description: 'Reference card for Price Volume Divergence 20D: definition, scale, history, availability, and interpretation.'
source_id: price-volume-divergence-20d-479884a35beae7b4
corpus: technical-features
original_path: features/price-volume-divergence-20d.md
raw_file: raw/price-volume-divergence-20d-479884a35beae7b4/features/price-volume-divergence-20d.md
content_sha256: 974f1347824c1b99b95719ac882342f36380711f7917d65e19803551ecc30fe8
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
- entities/price-volume-divergence-20d.md
concepts:
- concepts/volume-activity.md
sources:
- id: price-volume-divergence-20d-479884a35beae7b4
  resource: ../../raw/price-volume-divergence-20d-479884a35beae7b4/features/price-volume-divergence-20d.md
  title: features/price-volume-divergence-20d.md
---

# Price Volume Divergence 20D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Price Volume Divergence 20D**, in the **Volume activity** navigation family, as: Log Return 5D * Volume ZScore 20D[^price-volume-divergence-20d-479884a35beae7b4]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | log return times standard deviations[^price-volume-divergence-20d-479884a35beae7b4] |
| Historical observations / parameters | 20 trading observation(s)[^price-volume-divergence-20d-479884a35beae7b4] |
| Publication lag (sessions) | 0[^price-volume-divergence-20d-479884a35beae7b4] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^price-volume-divergence-20d-479884a35beae7b4]

## Interpretation notes

- This is a product, not a difference. A positive value can result from two positive or two negative inputs; inspect the components before describing the relationship.[^price-volume-divergence-20d-479884a35beae7b4]
- Distinguish volume levels relative to history, volume changes, and return/volume relationships. Elevated activity alone does not specify price direction.[^price-volume-divergence-20d-479884a35beae7b4]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^price-volume-divergence-20d-479884a35beae7b4]

## Connections

- [Price Volume Divergence 20D](../entities/price-volume-divergence-20d.md) — canonical feature documentation.
- [Volume activity](../concepts/volume-activity.md) — family interpretation and related measurements.
- [Log Return 5D](log-return-5d-f1f7413a7912a5c7.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-volume-divergence-20d-479884a35beae7b4]
- [Volume ZScore 20D](volume-zscore-20d-e673609330670838.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-volume-divergence-20d-479884a35beae7b4]
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-volume-divergence-20d-479884a35beae7b4]
- [Up Volume Share 20D](up-volume-share-20d-fc89bd6456b20391.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^price-volume-divergence-20d-479884a35beae7b4]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^price-volume-divergence-20d-479884a35beae7b4]

[^price-volume-divergence-20d-479884a35beae7b4]: [Original features/price-volume-divergence-20d.md](../../raw/price-volume-divergence-20d-479884a35beae7b4/features/price-volume-divergence-20d.md)
<!-- END GENERATED -->

## Human notes

