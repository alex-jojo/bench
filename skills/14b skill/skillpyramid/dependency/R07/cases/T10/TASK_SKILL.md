# Store Close Schedule Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical data aggregation to deliver one signed total per period, store, and reporting line (`store_totals`) using pre-attached dictionary and index.

## Possible Strategies
Follow the sequence: Expand store/period/account groups → Map lines to reporting categories → Aggregate totals → Publish result. Leverage pre-attached `dictionary_attached` and `account_index` from starting_stock to avoid redundant steps.

## Retrieved Lessons
- **dependency-r07-r05**: Confirmed that `expand_store` is required to unlock `source_rows` for mapping, and `map_lines` directly produces `mapped_rows` when prerequisites are met.
- **hierarchical-data-materialization-workflow**: Validated that group expansion (store, period, account) is necessary to unlock data for aggregation by grouping keys.
- **dependency-r07-r14**: Avoid calling `load_dictionary` if `dictionary_attached` is already present in starting_stock to prevent candidate voiding.

## Execution Checklist
1. **Expand groups**:
   - Use `expand_store` to unlock `source_rows` (required for `map_lines`).
   - Use `expand_period` to expose period group data for aggregation.
   - Use `expand_account` to ensure account group data is accessible for grouping.
2. **Map lines**:
   - Apply `map_lines` using `source_rows` (from `expand_store`) and pre-existing `account_index` to produce `mapped_rows`.
3. **Aggregate totals**:
   - Use `aggregate` on `mapped_rows`, grouping by period, store, and reporting line to generate `store_totals`.
4. **Publish**:
   - Call `publish` once `store_totals` is available and all required outputs are materialized.

## Cautions
- **Avoid redundant operations**: Do not call `load_dictionary` or `index_accounts` if `dictionary_attached` and `account_index` are already in starting_stock.
- **Work unit budget**: This sequence consumes 5 work units (3 for expansions, 1 for mapping, 1 for aggregation), matching the available resources.
- **Single-use operations**: Reusing any tool after its first application will void the candidate. Confirm all required outputs are newly generated.
- **Prerequisite validation**: Ensure `source_rows` (from `expand_store`) and `account_index` are present before calling `map_lines`.

Current observations and environment feedback always override this skill.