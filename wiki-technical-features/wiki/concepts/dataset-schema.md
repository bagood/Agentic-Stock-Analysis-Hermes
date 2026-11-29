---
type: concept
title: Dataset schema and exact field selection
description: Documented ticker CSV organization, 205 listed columns, 210 definitions, and explicit physical-schema gaps.
aliases: []
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:02:32Z'
source_count: 4
sources:
- id: readme-3186c44f3efd486e
  resource: ../sources/readme-3186c44f3efd486e.md
  title: Analysis instructions — collection source
- id: readme-5797f994a447dff6
  resource: ../sources/readme-5797f994a447dff6.md
  title: Technical feature knowledge base — guide source
- id: technical-feature-catalog-v1-1d2320657b931c88
  resource: ../sources/technical-feature-catalog-v1-1d2320657b931c88.md
  title: Technical feature catalog v1 — source
- id: technical-indicator-features-f987a0060aa4c002
  resource: ../sources/technical-indicator-features-f987a0060aa4c002.md
  title: Technical indicator CSV columns — source
---

# Dataset schema and exact field selection

<!-- BEGIN GENERATED -->
## Documented structure

The root README states that data live in ticker-named `.csv` files and points to the text inventory for their available columns.[^readme-3186c44f3efd486e] The feature guide describes a 210-feature interpretation collection, including five raw OHLCV definitions, and warns that raw definitions do not establish API raw-field availability.[^readme-5797f994a447dff6] The JSON identifies catalog version 1.0, market timezone Asia/Jakarta, and a reconstructed consumer catalog whose original backend catalog is unavailable.[^technical-feature-catalog-v1-1d2320657b931c88]

| Structure | Explicitly documented semantics | Evidence |
|---|---|---|
| Ticker CSV files | Filename represents the ticker; no mandatory ticker column is given | [^readme-3186c44f3efd486e] |
| Column inventory | Exact derived-indicator names, one per line | [^technical-indicator-features-f987a0060aa4c002] |
| JSON `features` | Exact feature name maps to meaning, unit_scale, lookback_sessions, publication_lag_sessions | [^technical-feature-catalog-v1-1d2320657b931c88] |
| Markdown card | Exact feature_name and derived family, definition, timing, interpretation and peers | [^readme-5797f994a447dff6] |
| Raw fields | Open/High/Low/Close in IDR per share; Volume in shares; lag 0; one trading observation | [^technical-feature-catalog-v1-1d2320657b931c88] |

> Synthesis: Reconciliation finds 205 names in the CSV inventory and 210 definitions in the catalog. The catalog-only names are `Open`, `High`, `Low`, `Close`, `Volume`. Therefore 205 derived columns are explicitly inventoried; check actual CSV headers before assuming the five raw fields are present. The inventory provides names, not substantive feature definitions, and earns no individual feature evidence votes.

## Field dictionary and selection

Use the [exact-name feature index](../entities/index.md) for all definitions and the [family index](index.md) to select related measurements. Every feature page carries an exact identifier, semantic unit/range, history/parameters, lag and source-listed peers. The catalog's formula field may name intermediate variables or auxiliary flow inputs.[^technical-feature-catalog-v1-1d2320657b931c88] Peer links are navigation, not proof of causality, dependency or supplied-field availability.[^readme-5797f994a447dff6]

> Synthesis: Input terms such as `Foreign Buy`, `Foreign Sell`, `Non Regular Volume`, `Non Regular Value`, and `Non Regular Frequency` occur in formulas, but are not standalone entries in the 205-column inventory. EMA, ATR stop, band, ADL and OBV intermediates similarly require implementation evidence before being assumed to be physical columns. No join to a second table is documented.

## Types, formats and unknowns

Binary definitions describe 0/1 semantic outputs; point, decimal, signed-log, correlation, annualized-volatility, ratio and IDR/share units are separately specified by feature.[^technical-feature-catalog-v1-1d2320657b931c88] numeric_type and generating_function were excluded from the card design.[^readme-5797f994a447dff6]

> Synthesis: Neither semantic units nor a binary domain establish physical Pandas/SQL dtypes. No date-column name, date-string format, CSV data-root path, delimiter customization, row key, uniqueness rule, exchange-calendar continuity, adjustment basis, timestamp precision or database table is supplied. Inspect these in actual data. `Asia/Jakarta` is the documented market timezone, not proof of the timezone encoding of any CSV field.

## Retrieval handoff

> Synthesis: Inspect file headers and types; choose the ticker file by its filename; match exact column names; resolve the actual session-date field and encoding; establish ordering and uniqueness for the question; then coerce selected numeric fields while retaining a conversion-error count. Keep missing columns distinct from null cells. Never synthesize an absent feature as zero. Use the [Pandas guide](schema-aware-analysis.md) only after these prerequisites are met.

## Remaining candidate

Ticker CSV storage has only one substantive source, the [root README summary](../sources/readme-3186c44f3efd486e.md). Its statement is preserved above; the separate `ticker-csv-storage` concept remains unmaterialized. The broader schema page qualifies through the catalog, guide and column inventory as well as the README.

[^readme-3186c44f3efd486e]: [Analysis instructions — collection source](../sources/readme-3186c44f3efd486e.md)
[^readme-5797f994a447dff6]: [Technical feature knowledge base — guide source](../sources/readme-5797f994a447dff6.md)
[^technical-feature-catalog-v1-1d2320657b931c88]: [Technical feature catalog v1 — source](../sources/technical-feature-catalog-v1-1d2320657b931c88.md)
[^technical-indicator-features-f987a0060aa4c002]: [Technical indicator CSV columns — source](../sources/technical-indicator-features-f987a0060aa4c002.md)
<!-- END GENERATED -->

## Human notes

