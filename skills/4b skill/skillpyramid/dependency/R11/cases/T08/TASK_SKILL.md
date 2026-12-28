# Ledger Close: Period-Store-Reporting Line Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform accounting data aggregation to deliver signed totals per period, store, and reporting line while preserving year-end adjustment batch entries.

## Possible Strategies
1. **Verify available outputs** to identify missing prerequisites (e.g., `account_index`, `dictionary_attached`)
2. **Index accounts** if required to link source accounts to supplier records
3. **Map lines** to establish reporting structure using `map_lines`
4. **Aggregate** with period/store grouping keys to produce `store_totals`
5. **Publish** when `store_totals` contains signed totals per period/store/reporting line

## Retrieved Lessons
- **Use specific tool for required output**: Apply `aggregate` directly to produce `store_totals` with period/store grouping
- **Index accounts first**: `index_accounts` is required to generate `account_index` for mapping lines
- **Expand groups sequentially**: `expand_period` → `expand_store` ensures data structure for aggregation

## Execution Checklist
1. **Inspect** worksheet to confirm `source_rows` and `period_expanded`/`store_expanded` are available
2. **Apply `index_accounts`** if `account_index` is missing (required for mapping lines)
3. **Run `map_lines`** to assign reporting lines to source rows
4. **Execute `aggregate`** with grouping keys: `period` and `store` to produce `store_totals`
5. **Verify** `store_totals` contains:
   - Signed totals per period/store
   - Year-end adjustment entries preserved (not aggregated)
   - Correct reporting line assignments
6. **Publish** when all criteria are met (no irreversible failures, work units available)

## Cautions
- **Do not reapply** already performed operations (e.g., `aggregate` after it's been used)
- **Exclude year-end adjustments** from aggregation by ensuring grouping keys do not include them
- **Monitor work units** - each operation consumes 1 work unit
- **Avoid expanding unnecessary groups** (e.g., `expand_account` if not required for reporting lines)
- **Check for prerequisite failures** - if `period_expanded` is missing, `aggregate` will fail

Current observations and environment feedback always override this skill.