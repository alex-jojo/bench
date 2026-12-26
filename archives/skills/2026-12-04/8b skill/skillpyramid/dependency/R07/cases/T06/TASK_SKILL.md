# Ledger Close Group Index Aggregate

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver signed totals per period, store, and reporting line by expanding groups, indexing accounts, mapping lines, and aggregating totals while respecting resource constraints.

## Possible Strategies
1. Load account dictionary to enable account mapping
2. Expand account and store groups (period already expanded in starting_stock)
3. Index accounts to link source data to reporting lines
4. Map source rows to reporting lines using dictionary and indexes
5. Aggregate mapped rows to produce store_totals
6. Publish final worksheet with signed totals

## Retrieved Lessons
- **group-expansion-indexing-prerequisites**: Requires expanding account/store groups and creating account index before mapping
- **dependency-r07-r07**: Aggregation depends on mapped_rows and requires period/store expansion
- **dependency-r07-r17**: Mapping must occur after all group expansions and indexing

## Execution Checklist
1. **Load Dictionary** (`load_dictionary`) - Attach account dictionary to workbook (required for account mapping)
2. **Expand Account** (`expand_account`) - Open account group to produce `account_expanded`
3. **Expand Store** (`expand_store`) - Open store group to produce `store_expanded`
4. **Index Accounts** (`index_accounts`) - Create account index linking source accounts to reporting keys
5. **Map Lines** (`map_lines`) - Assign reporting lines to source rows using `account_index` and `dictionary_attached`
6. **Aggregate Totals** (`aggregate`) - Produce store_totals by period/store/reporting line
7. **Publish** (`publish`) - Submit worksheet when `store_totals` is available in `available_outputs`

## Cautions
- Dictionary attachment is mandatory - missing `dictionary_attached` blocks account indexing
- Period expansion is already in starting_stock - avoid redundant expansion
- Work units limit: 6 total units required for core operations (load_dict, expand_account, expand_store, index_accounts, map_lines, aggregate)
- Prerequisite validation: Confirm `account_expanded`, `store_expanded`, `account_index` exist before mapping
- Single-use processing: Once expanded groups or indexes are applied, they cannot be reused

Current observations and environment feedback always override this skill.