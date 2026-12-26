# Year-End Adjustment Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical worksheet aggregation to deliver `store_totals` with one signed total per period-store-reporting line combination, preserving year-end adjustment entries.

## Possible Strategies
1. Confirm `account_index` exists via `index_accounts` (requires `account_expanded` from starting stock)
2. Map `source_rows` to reporting lines via `map_lines` (requires `account_index`)
3. Aggregate mapped data by period-store-reporting line using `aggregate`
4. Publish when `store_totals` is available

## Retrieved Lessons
- From *dependency-r06-r05*: `index_accounts` must precede `map_lines` to link accounts to supplier records
- From *structured-hierarchical-data-processing*: Aggregation requires mapped data with proper indexing
- From *dependency-r06-r07*: `aggregate` produces `store_totals` after mapping and indexing

## Execution Checklist
1. **Verify prerequisites**:
   - Confirm `account_expanded` and `source_rows` are present in starting stock
   - Check if `account_index` exists (inspect available outputs)

2. **Index accounts** (if missing):
   - Use `index_accounts` to create `account_index` (requires `account_expanded`)

3. **Map source rows**:
   - Apply `map_lines` to assign reporting lines (requires `source_rows` and `account_index`)

4. **Aggregate data**:
   - Use `aggregate` with grouping keys: period, store, reporting line
   - Ensure signed amounts are preserved per original entry

5. **Publish deliverable**:
   - Confirm `store_totals` is present in available outputs
   - Use `publish` to submit worksheet (costs 0 work units)

## Cautions
- Cannot reuse supplier-performed operations (check via `inspect`)
- Must preserve year-end adjustment entries during aggregation
- Work units limit (4 available) requires careful sequencing
- Aggregation must maintain signed amounts per original entry
- If `dictionary_attached` is missing, consider `load_dictionary` as a prerequisite for `index_accounts`

Current observations and environment feedback always override this skill.