# Data Aggregation with Grouping Keys

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data Aggregation Workflow for delivering one signed total per period, store, and reporting line using worksheet operations with limited work units and calls.

## Possible Strategies
1. Expand period and store groups to unlock source_rows
2. Index accounts if account_index is missing
3. Map original postings to reporting lines
4. Aggregate results by grouping keys
5. Verify resource constraints before final publication

## Retrieved Lessons
- From **dependency-r11-r20**: Expanding store and period groups is required to enable source_rows, which are prerequisites for mapping operations.
- From **dependency-r11-r07**: The sequence index_accounts → map_lines → aggregate → publish is necessary for generating store_totals.
- From **dependency-r11-r05**: Period expansion must occur before mapping to ensure source_rows availability for reporting-line assignment.

## Execution Checklist
1. **Verify initial state**: Check available_outputs for period_expanded, store_expanded, and account_index
2. **Expand period group**: Use `expand_period` to generate period_expanded and source_rows (required for mapping)
3. **Index accounts**: If account_index is missing, run `index_accounts` to link source accounts to supplier records
4. **Map lines**: Execute `map_lines` to assign reporting lines to postings (requires source_rows and account_index)
5. **Aggregate results**: Run `aggregate` with grouping keys (period, store, reporting line) to produce store_totals
6. **Publish**: Confirm store_totals exists and work_units ≥ 1 before executing `publish`

## Cautions
- Never reuse outputs marked as void by the system
- Verify work_units ≥ 1 before any processing step (each operation consumes 1 work unit)
- Period expansion may consume multiple work units
- Publication must only occur when all required outputs (store_totals) are present
- Avoid unnecessary expansions (e.g., store_expanded is not required for this deliverable)

Current observations and environment feedback always override this skill.