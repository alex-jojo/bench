# Ledger Close: Period-Store Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Aggregate worksheet data into store-level totals per period and reporting line, ensuring compliance with financial reporting standards.

## Possible Strategies
1. **Expand Grouping Structures**: Use `expand_period` and `expand_store` to materialize period and store-level groupings required for accurate aggregation.
2. **Attach Dictionary**: Apply `load_dictionary` to link account codes to supplier records, ensuring mapping consistency.
3. **Map Reporting Lines**: Use `map_lines` to assign reporting lines to source postings, aligning with the target deliverable.
4. **Aggregate Data**: Apply `aggregate` to generate `store_totals` with per-period, per-store, and per-reporting-line breakdowns.
5. **Publish Results**: Submit the worksheet for publication once all prerequisites are met.

## Retrieved Lessons
- **publication-workflow-preparation**: Expand groups and attach dictionaries before aggregation to ensure data integrity.
- **dependency-r01-r07**: Load dictionary, map lines, and aggregate in sequence to produce `store_totals` efficiently.
- **dependency-r01-r05**: Map lines require a loaded dictionary and expanded account groups for accurate reporting.

## Execution Checklist
1. **Expand Period Group**: Use `expand_period` to open the period group, ensuring period-level granularity.
2. **Expand Store Group**: Use `expand_store` to open the store group, ensuring store-level specificity.
3. **Load Account Dictionary**: Execute `load_dictionary` to attach the account dictionary, enabling accurate mapping.
4. **Map Reporting Lines**: Apply `map_lines` to assign reporting lines to source postings, leveraging the attached dictionary.
5. **Aggregate Totals**: Use `aggregate` to generate `store_totals`, ensuring totals are calculated per period, store, and reporting line.
6. **Publish Worksheet**: Execute `publish` to submit the worksheet, confirming `store_totals` meet deliverable criteria.

## Cautions
- **Avoid Redundant Expansions**: Do not re-expand already materialized groups (e.g., `period_expanded`, `store_expanded`) if they are already present.
- **Verify Dictionary Attachment**: Ensure `load_dictionary` is applied before `map_lines` to prevent mapping errors.
- **Check Prerequisites**: Confirm `mapped_rows` and `dictionary_attached` are available before calling `aggregate`.
- **Publication Validity**: Only publish when `store_totals` are present and the worksheet meets all deliverable requirements.

Current observations and environment feedback always override this skill.