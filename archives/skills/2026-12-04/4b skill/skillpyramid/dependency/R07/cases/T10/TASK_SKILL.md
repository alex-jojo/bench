# Ledger Close: Period-Store-Reporting Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial ledger processing to deliver signed totals per period, store, and reporting line using minimal calls and work units.

## Possible Strategies
1. **Group Expansion**: Expand account, period, and store groups to expose necessary data layers.
2. **Mapping**: Use pre-indexed account data and attached dictionary to assign reporting lines.
3. **Aggregation**: Generate store-level totals via grouping keys after data expansion.
4. **Publication**: Submit worksheet once required outputs (store_totals) are validated.

## Retrieved Lessons
- **Tool-Driven Materialization**: Expand groups (`expand_account`, `expand_period`, `expand_store`) to unlock required outputs.
- **Reporting-Line Mapping**: Use `map_lines` with `account_index` and `dictionary_attached` for line assignment.
- **Group-Based Aggregation**: Apply `aggregate` on period-store combinations to produce `store_totals`.

## Execution Checklist
1. **Inspect Current State**: Confirm available outputs (e.g., `account_index`, `dictionary_attached`) and missing outputs (e.g., `account_expanded`, `period_expanded`, `store_expanded`).
2. **Expand Groups**: 
   - If `account_expanded` is missing, apply `expand_account`.
   - If `period_expanded` is missing, apply `expand_period`.
   - If `store_expanded` is missing, apply `expand_store`.
3. **Map Reporting Lines**: Use `map_lines` to assign lines to postings (requires `account_index` and `dictionary_attached`).
4. **Aggregate Totals**: Apply `aggregate` to produce `store_totals` via period-store grouping.
5. **Publish Worksheet**: Submit for publication once `store_totals` is validated in `available_outputs`.

## Cautions
- **Avoid Redundant Operations**: Do not reapply tools already performed (e.g., `expand_account` if `account_expanded` is already present).
- **Prerequisite Checks**: Ensure `account_index` and `dictionary_attached` are available before `map_lines`.
- **Work Unit Management**: Prioritize operations with minimal work unit cost (e.g., `inspect`, `aggregate`).
- **Order Sensitivity**: Expand account/store before mapping to ensure data alignment.
- **Publication Triggers**: Only publish when `store_totals` is explicitly generated, not pre-existing data.

Current observations and environment feedback always override this skill.