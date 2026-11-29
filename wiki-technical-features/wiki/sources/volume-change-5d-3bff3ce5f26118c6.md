---
type: source
title: Volume Change 5D — source card
description: 'Reference card for Volume Change 5D: definition, scale, history, availability, and interpretation.'
source_id: volume-change-5d-3bff3ce5f26118c6
corpus: technical-features
original_path: features/volume-change-5d.md
raw_file: raw/volume-change-5d-3bff3ce5f26118c6/features/volume-change-5d.md
content_sha256: 7ca1813b22d1ac1e8f4757a83ff52cc31ab84387a6b5ae435df21f5a899cc4b7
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
- entities/volume-change-5d.md
concepts:
- concepts/volume-activity.md
sources:
- id: volume-change-5d-3bff3ce5f26118c6
  resource: ../../raw/volume-change-5d-3bff3ce5f26118c6/features/volume-change-5d.md
  title: features/volume-change-5d.md
---

# Volume Change 5D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Volume Change 5D**, in the **Volume activity** navigation family, as: Volume(t)/Volume(t-5) - 1[^volume-change-5d-3bff3ce5f26118c6]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | decimal ratio[^volume-change-5d-3bff3ce5f26118c6] |
| Historical observations / parameters | 5-row difference[^volume-change-5d-3bff3ce5f26118c6] |
| Publication lag (sessions) | 0[^volume-change-5d-3bff3ce5f26118c6] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^volume-change-5d-3bff3ce5f26118c6]

## Interpretation notes

- Read 0.02 as 2% and -0.02 as -2%. Keep the formula’s numerator and denominator when explaining the percentage.[^volume-change-5d-3bff3ce5f26118c6]
- Distinguish volume levels relative to history, volume changes, and return/volume relationships. Elevated activity alone does not specify price direction.[^volume-change-5d-3bff3ce5f26118c6]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^volume-change-5d-3bff3ce5f26118c6]

## Connections

- [Volume Change 5D](../entities/volume-change-5d.md) — canonical feature documentation.
- [Volume activity](../concepts/volume-activity.md) — family interpretation and related measurements.
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volume-change-5d-3bff3ce5f26118c6]
- [Volume Change 1D](volume-change-1d-698355a5148f6480.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volume-change-5d-3bff3ce5f26118c6]
- [Up Volume Share 20D](up-volume-share-20d-fc89bd6456b20391.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volume-change-5d-3bff3ce5f26118c6]
- [Price Volume Divergence 20D](price-volume-divergence-20d-479884a35beae7b4.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^volume-change-5d-3bff3ce5f26118c6]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^volume-change-5d-3bff3ce5f26118c6]

[^volume-change-5d-3bff3ce5f26118c6]: [Original features/volume-change-5d.md](../../raw/volume-change-5d-3bff3ce5f26118c6/features/volume-change-5d.md)
<!-- END GENERATED -->

## Human notes

