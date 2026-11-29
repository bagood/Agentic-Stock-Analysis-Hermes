---
type: concept
title: Percentage Volume Oscillator
description: Feature family with 5 defined measurements and their interpretation boundaries.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:07:02Z'
source_count: 6
sources:
- id: pvo-histogram-7594ad0970594dd1
  resource: ../sources/pvo-histogram-7594ad0970594dd1.md
  title: PVO Histogram — source card
- id: pvo-histogram-change-5d-cdec47ce27012f46
  resource: ../sources/pvo-histogram-change-5d-cdec47ce27012f46.md
  title: PVO Histogram Change 5D — source card
- id: pvo-positive-9b2ee89577247318
  resource: ../sources/pvo-positive-9b2ee89577247318.md
  title: PVO Positive — source card
- id: pvo-signal-9372441fd37d5d93
  resource: ../sources/pvo-signal-9372441fd37d5d93.md
  title: PVO Signal — source card
- id: pvo-value-3218f48141fc55fa
  resource: ../sources/pvo-value-3218f48141fc55fa.md
  title: PVO Value — source card
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# Percentage Volume Oscillator

<!-- BEGIN GENERATED -->
## Definition and purpose

This is the **Percentage Volume Oscillator** navigation family used by its explanatory cards.[^pvo-histogram-change-5d-cdec47ce27012f46] The catalog supplies the member definitions, units, historical dependencies, and publication lags; grouping does not supply an additional trading rule.[^technical-feature-catalog-v1-1d2320657b931c88]

## Measurements in this family

| Exact feature | Unit / scale | Lag (sessions) |
|---|---|---|
| [PVO Histogram Change 5D](../entities/pvo-histogram-change-5d.md) | percentage points (2 means 2%) | 0[^pvo-histogram-change-5d-cdec47ce27012f46] |
| [PVO Histogram](../entities/pvo-histogram.md) | percentage points (2 means 2%) | 0[^pvo-histogram-7594ad0970594dd1] |
| [PVO Positive](../entities/pvo-positive.md) | binary 0/1 | 0[^pvo-positive-9b2ee89577247318] |
| [PVO Signal](../entities/pvo-signal.md) | percentage points (2 means 2%) | 0[^pvo-signal-9372441fd37d5d93] |
| [PVO Value](../entities/pvo-value.md) | percentage points (2 means 2%) | 0[^pvo-value-3218f48141fc55fa] |

## Interpretation

- Read 2 as 2%, not 200%. Changes and histogram differences remain in percentage-point units.[^pvo-histogram-change-5d-cdec47ce27012f46]
- PVO compares volume EMAs. Its sign describes their volume relationship and does not by itself establish price direction.[^pvo-histogram-change-5d-cdec47ce27012f46]

## Relationships and methodology

> Synthesis: Open an individual feature page to retain its exact definition, numerator/denominator, lookback, and availability together. A level, its flag and its change describe different views of an underlying measurement; compare their semantic roles before treating agreement as confirmation.

[Feature methodology](feature-methodology.md) · [Analytical interpretation](analytical-interpretation.md) · [Pandas workflow](schema-aware-analysis.md)

> Synthesis: These cards and the reconstructed catalog are related artifacts. Their distinct IDs qualify this synthesis, but do not establish independent empirical evidence.

[^pvo-histogram-7594ad0970594dd1]: [PVO Histogram — source card](../sources/pvo-histogram-7594ad0970594dd1.md)
[^pvo-histogram-change-5d-cdec47ce27012f46]: [PVO Histogram Change 5D — source card](../sources/pvo-histogram-change-5d-cdec47ce27012f46.md)
[^pvo-positive-9b2ee89577247318]: [PVO Positive — source card](../sources/pvo-positive-9b2ee89577247318.md)
[^pvo-signal-9372441fd37d5d93]: [PVO Signal — source card](../sources/pvo-signal-9372441fd37d5d93.md)
[^pvo-value-3218f48141fc55fa]: [PVO Value — source card](../sources/pvo-value-3218f48141fc55fa.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

