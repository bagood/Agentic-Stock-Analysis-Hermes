---
type: source
title: Return Volume Correlation 60D — source card
description: 'Reference card for Return Volume Correlation 60D: definition, scale, history, availability, and interpretation.'
source_id: return-volume-correlation-60d-901b1cfd2fd2789b
corpus: technical-features
original_path: features/return-volume-correlation-60d.md
raw_file: raw/return-volume-correlation-60d-901b1cfd2fd2789b/features/return-volume-correlation-60d.md
content_sha256: 0faa007da2dc448d38ab2d5e9d554a69f3ddfa5599eff65151f0c5cdfd69962b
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
- entities/return-volume-correlation-60d.md
concepts:
- concepts/volume-activity.md
sources:
- id: return-volume-correlation-60d-901b1cfd2fd2789b
  resource: ../../raw/return-volume-correlation-60d-901b1cfd2fd2789b/features/return-volume-correlation-60d.md
  title: features/return-volume-correlation-60d.md
---

# Return Volume Correlation 60D — source card

<!-- BEGIN GENERATED -->
## Summary

The card defines **Return Volume Correlation 60D**, in the **Volume activity** navigation family, as: corr(log return 1D, Volume change 1D,60)[^return-volume-correlation-60d-901b1cfd2fd2789b]

## Measurement and timing

| Property | Documented value |
|---|---|
| Unit and scale | correlation -1..1[^return-volume-correlation-60d-901b1cfd2fd2789b] |
| Historical observations / parameters | 60 plus prior observation[^return-volume-correlation-60d-901b1cfd2fd2789b] |
| Publication lag (sessions) | 0[^return-volume-correlation-60d-901b1cfd2fd2789b] |

Lookbacks count trading observations rather than calendar days or forecast sessions. Current rows are included unless a prior-row rule is explicit; nominal lookback does not guarantee convergence warmup.[^return-volume-correlation-60d-901b1cfd2fd2789b]

## Interpretation notes

- Positive and negative values describe the sign of the historical association; zero describes no linear association in that window. Correlation does not establish causation or forecast direction.[^return-volume-correlation-60d-901b1cfd2fd2789b]
- Distinguish volume levels relative to history, volume changes, and return/volume relationships. Elevated activity alone does not specify price direction.[^return-volume-correlation-60d-901b1cfd2fd2789b]
- Catalog lag 0 means no extra publication shift is specified. It does not establish that a supplied session bar is complete or that data are current.[^return-volume-correlation-60d-901b1cfd2fd2789b]

## Connections

- [Return Volume Correlation 60D](../entities/return-volume-correlation-60d.md) — canonical feature documentation.
- [Volume activity](../concepts/volume-activity.md) — family interpretation and related measurements.
- [Log Return 1D](log-return-1d-7cb66530802f3b1c.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^return-volume-correlation-60d-901b1cfd2fd2789b]
- [Volume Change 1D](volume-change-1d-698355a5148f6480.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^return-volume-correlation-60d-901b1cfd2fd2789b]
- [Volume ZScore 60D](volume-zscore-60d-ce10f581504fc905.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^return-volume-correlation-60d-901b1cfd2fd2789b]
- [Volume](volume-2680fdb2783b68cc.md) — source-listed related feature (a peer link does not establish a dependency or causality).[^return-volume-correlation-60d-901b1cfd2fd2789b]

## Limitations

The card gives no storage dtype or generating function; related-card links do not establish that their values are present in a supplied payload.[^return-volume-correlation-60d-901b1cfd2fd2789b]

[^return-volume-correlation-60d-901b1cfd2fd2789b]: [Original features/return-volume-correlation-60d.md](../../raw/return-volume-correlation-60d-901b1cfd2fd2789b/features/return-volume-correlation-60d.md)
<!-- END GENERATED -->

## Human notes

