# Ledger Close: Period-Store Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process financial worksheets to generate `store_totals` with signed totals per (period, store, reporting_line) while preserving year-end adjustment batch entries.

## Possible Strategies
1. **Expand hierarchical groups** in sequence (period → store → account) to materialize grouped data.
2. **Attach the account dictionary** if `dictionary_attached` is missing from starting stock.
3. **Map source rows** to reporting lines using `map_lines` after dictionary attachment.
4. **Aggregate totals** with `aggregate` to produce `store_totals` per period-store-combination.
5. **Validate output** ensures batch entries (e.g., year-end adjustments) are preserved in `store_totals`.

## Retrieved Lessons
- **Hierarchical grouping**: Expand `period_expanded`, `store_expanded`, and `account_expanded` in sequence to enable reporting-line mapping (from `hierarchical-grouping-and-dictionary-processing-for-publication`).
- **Dictionary attachment**: Use `load_dictionary` if `dictionary_attached` is not pre-loaded (from `dependency-r01-r04`).
- **Batch preservation**: Ensure `source_rows` from starting stock are not overridden during aggregation (from `dependency-r01-r03`).
- **Aggregation patterns**: Use `aggregate` to produce `store_totals` after mapping (from `dependency-r01-r08`).

## Execution Checklist
1. **Check expansions**: Confirm `period_expanded`, `store_expanded`, and `account_expanded` are available (starting stock includes these).
2. **Attach dictionary**: If `dictionary_attached` is missing, execute `load_dictionary`.
3. **Map lines**: Run `map_lines` to assign reporting lines to source rows (requires `dictionary_attached` and `account_expanded`).
4. **Aggregate totals**: Use `aggregate` to generate `store_totals` per (period, store) combination.
5. **Validate totals**: Ensure `store_totals` contains signed values and preserves batch entries (e.g., equal signed amounts for year-end adjustments).
6. **Publish**: Execute `publish` only when `store_totals` meets deliverable criteria and batch entries are intact.

## Cautions
- **Avoid reusing operations**: Do not reapply `expand_account`, `expand_period`, or `expand_store` if already executed (voids the candidate).
- **Preserve batch entries**: Aggregation must not override original entries from the supplier's batch (e.g., year-end adjustments).
- **Dictionary dependency**: `map_lines` requires `dictionary_attached`; missing it invalidates the process.
- **Call efficiency**: Minimize operations to meet `release_candidates` and `work_units` constraints.
- **Publication trigger**: `publish` is valid only when `store_totals` contains signed totals per (period, store, reporting_line).

Current observations and environment feedback always override this skill.