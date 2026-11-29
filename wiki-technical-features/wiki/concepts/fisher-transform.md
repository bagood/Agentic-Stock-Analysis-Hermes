---
type: concept
title: Fisher transform
description: Feature family with 7 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 8
sources:
- id: fisher-change-5d-6f2cd504dc92e494
  resource: ../sources/fisher-change-5d-6f2cd504dc92e494.md
  title: Fisher Change 5D — source card
- id: fisher-down-trend-6dee3bedbbed2a07
  resource: ../sources/fisher-down-trend-6dee3bedbbed2a07.md
  title: Fisher Down Trend — source card
- id: fisher-reversal-aa0200a1bd94710b
  resource: ../sources/fisher-reversal-aa0200a1bd94710b.md
  title: Fisher Reversal — source card
- id: fisher-spread-68fa67422e42a1b9
  resource: ../sources/fisher-spread-68fa67422e42a1b9.md
  title: Fisher Spread — source card
- id: fisher-transform-44035031608bb6fb
  resource: ../sources/fisher-transform-44035031608bb6fb.md
  title: Fisher Transform — source card
- id: fisher-transform-trigger-a78ad92c576aeeb1
  resource: ../sources/fisher-transform-trigger-a78ad92c576aeeb1.md
  title: Fisher Transform Trigger — source card
- id: fisher-up-trend-14419d7d90160fcf
  resource: ../sources/fisher-up-trend-14419d7d90160fcf.md
  title: Fisher Up trend — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# Fisher transform

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Fisher transform** navigation family used by its explanatory cards.[^fisher-change-5d-6f2cd504dc92e494] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [Fisher Change 5D](../entities/fisher-change-5d.md) | dimensionless transform units | 0[^fisher-change-5d-6f2cd504dc92e494] |
| [Fisher Down Trend](../entities/fisher-down-trend.md) | binary 0/1 | 0[^fisher-down-trend-6dee3bedbbed2a07] |
| [Fisher Reversal](../entities/fisher-reversal.md) | binary 0/1 | 0[^fisher-reversal-aa0200a1bd94710b] |
| [Fisher Spread](../entities/fisher-spread.md) | dimensionless transform units | 0[^fisher-spread-68fa67422e42a1b9] |
| [Fisher Transform Trigger](../entities/fisher-transform-trigger.md) | dimensionless transform units | 0[^fisher-transform-trigger-a78ad92c576aeeb1] |
| [Fisher Transform](../entities/fisher-transform.md) | dimensionless transform units | 0[^fisher-transform-44035031608bb6fb] |
| [Fisher Up trend](../entities/fisher-up-trend.md) | binary 0/1 | 0[^fisher-up-trend-14419d7d90160fcf] |

## Interpretation

- Distinguish the transform, previous-value trigger, spread, and change. A reversal flag identifies a comparison change without specifying the new direction.[^fisher-change-5d-6f2cd504dc92e494]
- Use the corresponding level or state features to identify the direction of the change.[^fisher-reversal-aa0200a1bd94710b]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^fisher-change-5d-6f2cd504dc92e494]: [Fisher Change 5D — source card](../sources/fisher-change-5d-6f2cd504dc92e494.md)
[^fisher-down-trend-6dee3bedbbed2a07]: [Fisher Down Trend — source card](../sources/fisher-down-trend-6dee3bedbbed2a07.md)
[^fisher-reversal-aa0200a1bd94710b]: [Fisher Reversal — source card](../sources/fisher-reversal-aa0200a1bd94710b.md)
[^fisher-spread-68fa67422e42a1b9]: [Fisher Spread — source card](../sources/fisher-spread-68fa67422e42a1b9.md)
[^fisher-transform-44035031608bb6fb]: [Fisher Transform — source card](../sources/fisher-transform-44035031608bb6fb.md)
[^fisher-transform-trigger-a78ad92c576aeeb1]: [Fisher Transform Trigger — source card](../sources/fisher-transform-trigger-a78ad92c576aeeb1.md)
[^fisher-up-trend-14419d7d90160fcf]: [Fisher Up trend — source card](../sources/fisher-up-trend-14419d7d90160fcf.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

