---
type: overview
title: Technical features — collection overview
description: Entry point for the schema, 210 feature contracts in 27 families, methodology
  and Pandas analysis guidance.
created: '2026-11-14T02:02:32Z'
generated:
  by: llm-wiki-markdown/gpt-6
  at: '2026-11-14T02:02:32Z'
total_sources: 215
total_pages: 457
---

# Technical features — collection overview

<!-- BEGIN GENERATED -->
## Purpose and coverage

This knowledge layer helps an LLM retrieve exact technical-feature definitions, preserve their units and temporal availability, and plan descriptive calculations over the underlying data. It documents 215 accepted reference files, 210 feature contracts and 27 navigation families. It contains documentation rather than market observations or statistical results.

## Start here

1. [Dataset schema and field selection](concepts/dataset-schema.md) — documented ticker CSV organization, 205 listed derived columns, five additional raw definitions, and physical-schema gaps.
2. [Feature methodology](concepts/feature-methodology.md) — calculation conventions, scales, historical observations, warmup and emitted-row publication lag.
3. [Analytical interpretation](concepts/analytical-interpretation.md) — select features by the question and separate measurements from inference.
4. [Schema-aware Pandas analysis](concepts/schema-aware-analysis.md) — recommended discovery, filtering, summaries, frequencies, correlations, grouping and trailing-window operations.
5. [Exact-name feature index](entities/index.md) — individual definitions and source-listed peers.
6. [Concept and family index](concepts/index.md) — all 27 families plus collection guidance.
7. [Source summaries](sources/index.md) — extraction layer with keyed citations to immutable originals.

## Organization and evidence

Each feature contract links its family, related peers, methodology, schema and Pandas guidance. Source summaries retain full source identities and reading coverage. The complete JSON semantic registry is retained in its source summary. Every materialized entity/concept has at least two accepted source IDs; catalog/card agreement meets that rule but is related documentation, not independent corroboration.

## Health and boundaries

- 215 distinct sources; 210 entity pages; 31 concept pages; one overview.
- One remaining single-source candidate: ticker CSV storage, preserved in the root README summary and schema page without a separate concept page.
- CSV files and observation values are outside this collection. Date-column names, physical dtypes, table names, keys, complete backend formulas and raw-column presence must be established from actual data where unspecified.
- Pandas recommendations are labeled Synthesis. No real-data analysis was executed during documentation generation.

See the [ingestion report](../INGESTION-REPORT.md) for counts, validation and repeatable operations.
<!-- END GENERATED -->

## Human notes

