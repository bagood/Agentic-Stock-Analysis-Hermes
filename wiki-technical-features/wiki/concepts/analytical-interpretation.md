---
type: concept
title: Analytical interpretation and feature selection
description: Translate analytical objectives into feature retrieval while preserving units, timing, and evidential limits.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:02:32Z'
source_count: 2
sources:
- id: readme-5797f994a447dff6
  resource: ../sources/readme-5797f994a447dff6.md
  title: Technical feature knowledge base — guide source
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
---

# Analytical interpretation and feature selection

<!-- BEGIN GENERATED -->
## Source-grounded interpretation contract

The guide requires exact-name selection, reading units/timing with each definition, and reporting factual values and calculations separately from analyst inference. Explicit differences in a supplied payload definition must be identified rather than mixed with catalog conventions.[^readme-5797f994a447dff6] The catalog itself does not establish freshness, continuity, raw availability or a complete model vector.[^technical-feature-catalog-v1-1d2320657b931c88]

Direction, strength, activity, variability and historical regime describe different measurements. ADX strength, PVO volume direction, channel width and volatility alone do not determine bullish or bearish price direction. Change/crossover flags may require levels to identify their direction; overbought/oversold labels do not guarantee reversals.[^readme-5797f994a447dff6]

Levels, threshold flags, changes and overlapping windows may reuse the same underlying information. Agreement does not automatically provide independent confirmation. Historical correlation, standardized divergence and regime labels are descriptive evidence, not causality, calibrated probabilities or guaranteed future outcomes.[^readme-5797f994a447dff6]

## Translating a question

> Synthesis: First identify whether the question concerns direction, relative price position, activity, movement magnitude, association or a threshold frequency. Then locate the exact feature and read its formula, denominator, unit, historical requirement and lag. Choose the statistic only after defining ticker scope, date scope, missingness policy and the population of observations. Compute over actual data; this wiki supplies no empirical results.

| Analytical objective | Retrieval route |
|---|---|
| Historical movement | [Returns and momentum](price-returns-and-momentum.md), [moving-average distance](moving-average-distance-and-spread.md) |
| Trend strength versus direction | [Directional movement / ADX](directional-movement-and-adx.md), [Aroon](aroon.md), [Vortex](vortex.md) |
| Range and magnitude | [Volatility](volatility.md), [Bollinger](bollinger-bands.md), [Donchian](donchian-channel.md), [Keltner](keltner-channel.md) |
| Participation and activity | [Volume activity](volume-activity.md), [foreign flow](foreign-flow.md), [non-regular trading](non-regular-trading.md) |
| Oscillator state | [RSI](rsi.md), [Stochastic](stochastic-oscillator.md), [Fisher](fisher-transform.md), [MFI](money-flow-index.md) |
| Historical regime | [Market regime](market-regime.md) |

> Synthesis: These routes are retrieval recommendations based on the source definitions; they are not weights, trade rules or calibrated feature rankings. Do not average unlike units as a composite score without a separate documented model. A mean of per-row ratios is not the ratio of underlying sums; feature means alone cannot recover a pooled economic exposure.

## Communicating computed findings

> Synthesis: Report exact fields, units, ticker and date scope, valid/missing observation counts, operation and parameters, then the computed observation. Interpret its meaning using the feature definition, and name material limitations. Separate “the measured statistic changed” from any hypothesis about why or what happens next. Association is not causation; descriptive summaries are not forecasts.

Use the [schema](dataset-schema.md), [methodology](feature-methodology.md), [exact-name feature index](../entities/index.md) and [Pandas workflow](schema-aware-analysis.md) together.

[^readme-5797f994a447dff6]: [Technical feature knowledge base — guide source](../sources/readme-5797f994a447dff6.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
<!-- END GENERATED -->

## Human notes

