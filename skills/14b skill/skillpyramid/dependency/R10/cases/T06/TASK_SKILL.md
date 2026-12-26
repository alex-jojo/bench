# Aggregate Store Totals with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data Aggregation and Reporting: Deliver `store_totals` grouped by period, store, and reporting line using validated prerequisites and resource constraints.

## Possible Strategies
1. Validate worksheet state and resource availability
2. Expand account and period groups if needed
3. Map original postings to reporting lines
4. Aggregate mapped data by period/store/reporting line
5. Publish final store_totals output

## Retrieved Lessons
- **inspect-and-validate-prerequisites**: Ensure operations are only applied when prerequisites are met (e.g., `source_rows` for `map_lines`, `mapped_rows` for `aggregate`)
- **dependency-r10-r07**: Index, map, aggregate sequence for store totals when `account_index` and `mapped_rows` are initially missing
- **dependency-r10-r10**: `map_lines` requires `source_rows` from `expand_account` for deliverables needing reporting-line assignment
- **dependency-r10-r06**: Dictionary-index-mapping workflow with resource tracking when expanded groups are preloaded

## Execution Checklist
1. **Inspect** worksheet to confirm available outputs, remaining work units (max 6), and calls (max 8)
2. **Expand_account** if `source_rows` is missing (required for `map_lines`)
3. **Expand_period** if `period_expanded` is missing (grouping key for `aggregate`)
4. **Index_accounts** to build account-to-supplier mapping (required for `map_lines`)
5. **Map_lines** to assign reporting lines to postings (produces `mapped_rows`)
6. **Aggregate** using grouping keys: period, store, reporting line (produces `store_totals`)
7. **Publish** when `store_totals` is available and all prerequisites are satisfied

## Cautions
- Operations are single-use and void the candidate if reused
- Must track remaining work units (max 6) and calls (max 8)
- Aggregation requires `mapped_rows` output, which depends on `expand_account` and `map_lines`
- Period expansion may be required for grouping keys in `aggregate`
- Avoid redundant operations like `expand_store` since `store_expanded` is already in starting_stock

Current observations and environment feedback always override this skill.