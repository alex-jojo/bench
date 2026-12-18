# Ledger Close - Store Totals Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals per period and reporting line by mapping source data and aggregating totals across stores and periods.

## Possible Strategies
1. Ensure source data availability from base_worksheet
2. Assign reporting lines to postings via mapping (map_lines)
3. Aggregate mapped data into store totals (aggregate)
4. Publish final signed totals

## Retrieved Lessons
- **Account Index Creation**: Use `index_accounts` to build the batch index linking source accounts to supplier record keys (from dependency-r09-r07)
- **Dictionary Attachment**: Load account dictionary with `load_dictionary` before mapping (from dependency-r09-r05)
- **Group Expansion**: Expand period group with `expand_period` to enable period-based aggregation (from dependency-r09-r02)
- **Mapping Prerequisites**: Ensure `account_expanded` and `dictionary_attached` before running `map_lines` (from dependency-r09-r05)
- **Single-Use Constraints**: Avoid reapplying operations after they've been used (from dependency-r09-r05)

## Execution Checklist
1. **Verify Source Data**: Confirm `base_worksheet` and `store_expanded` are available in `available_outputs`
2. **Create Account Index**: 
   - If `account_index` is missing, apply `index_accounts` (costs 1 call)
3. **Attach Dictionary**: 
   - Apply `load_dictionary` (costs 1 call) to attach account dictionary
4. **Expand Account Group**: 
   - Apply `expand_account` (costs 1 call) to produce `account_expanded`
5. **Map Reporting Lines**: 
   - Apply `map_lines` (costs 1 call) to generate `mapped_rows` (requires `account_expanded` and `dictionary_attached`)
6. **Expand Period Group**: 
   - Apply `expand_period` (costs 1 call) to produce `period_expanded` (required for period-based grouping)
7. **Aggregate Totals**: 
   - Apply `aggregate` (costs 1 call) to produce `store_totals` (requires `mapped_rows` and `period_expanded`)
8. **Publish Results**: 
   - Apply `publish` (costs 0 calls) when `store_totals` is available in `available_outputs`

## Cautions
- **Prerequisite Order**: `index_accounts` → `load_dictionary` → `expand_account` → `map_lines` must be completed before aggregation
- **Single-Use Operations**: Reapplying any tool after it's been used voids the candidate
- **Work Unit Limits**: Monitor remaining work units (initially 6) - each tool use consumes 1 work unit
- **Period Expansion**: Must expand period group explicitly as it's not included in starting_stock
- **Mapping Dependency**: `map_lines` requires both `account_expanded` and `dictionary_attached`
- **Grouping Requirements**: Final aggregation must include period, store, and reporting line grouping keys
- **Validation**: Always check `available_outputs` after each operation to confirm success

Current observations and environment feedback always override this skill.