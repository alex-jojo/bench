# Ledger Close: Period-Store Total Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals per period and reporting line by expanding period/store groups, indexing accounts, mapping reporting lines, and aggregating totals.

## Possible Strategies
1. Expand period and store groups to materialize period_expanded and store_expanded.
2. Load the account dictionary to enable accurate mapping.
3. Index accounts to create a mapping between source accounts and supplier records.
4. Map reporting lines using period_expanded, store_expanded, and account_index.
5. Aggregate totals by period, store, and reporting line to produce store_totals.
6. Publish the final worksheet when store_totals meets the deliverable criteria.

## Retrieved Lessons
- **Group-Oriented Workflow**: Expand account, period, and store groups first to enable downstream processing (group-oriented-workflow-for-worksheet-preparation).
- **Indexing and Mapping**: Use `index_accounts` and `map_lines` to structure data for aggregation (dependency-r06-r10).
- **Single-Use Operations**: Avoid reapplying expansions or indexes once performed (dependency-r06-r03).

## Execution Checklist
1. **Expand Period**: Use `expand_period` to generate `period_expanded` (required for mapping reporting lines).
2. **Expand Store**: Use `expand_store` to generate `store_expanded` (required for mapping reporting lines).
3. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary (required for accurate mapping).
4. **Index Accounts**: Use `index_accounts` to build the account index (required for mapping reporting lines).
5. **Map Lines**: Use `map_lines` to assign reporting lines using `period_expanded`, `store_expanded`, and `account_index`.
6. **Aggregate Totals**: Use `aggregate` with grouping keys `period`, `store`, and `reporting_line` to produce `store_totals`.
7. **Publish**: Use `publish` once `store_totals` is validated and no irreversible failures occur.

## Cautions
- **Irreversible Operations**: Do not reapply `expand_period`, `expand_store`, or `index_accounts` once performed.
- **Prerequisite Checks**: Ensure `period_expanded`, `store_expanded`, and `account_index` exist before calling `map_lines`.
- **Dictionary Dependency**: If `dictionary_attached` is missing, `map_lines` will fail; use `load_dictionary` to resolve this.
- **Aggregation Conflicts**: Avoid using `aggregate` before `map_lines` as it replaces `mapped_rows`.
- **Resource Limits**: Monitor `release_candidates` and `work_units` to avoid exceeding limits.

Current observations and environment feedback always override this skill.