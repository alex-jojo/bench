# Prepare Source Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare a worksheet with one original posting per row, including period, store, source account, and signed amount.

## Possible Strategies
1. Expand period and store groups to materialize data.
2. Map lines to generate source_rows.
3. Publish once all required outputs are materialized.

## Retrieved Lessons
- **Group Expansion Sequence**: Expand account, period, and store groups in sequence to materialize data (group-oriented-workflow-for-worksheet-preparation).
- **Output Formatting**: Ensure mapped_rows (from map_lines) matches the required source_rows structure (dependency-r06-r20).
- **Worksheet Structure**: Use expand_store after expand_period to ensure store data is properly contextualized (dependency-r06-r03).

## Execution Checklist
- **Check Available Outputs**: Confirm `period_expanded` and `store_expanded` are present. If not, apply `expand_period` and `expand_store`.
- **Map Lines**: Use `map_lines` to assign reporting lines and generate `mapped_rows` (which should match `source_rows`).
- **Validate Output**: Ensure `source_rows` contains period, store, source account, and signed amount per row.
- **Publish**: Submit the worksheet when `source_rows` is fully materialized and no irreversible failures occurred.

## Cautions
- Avoid redundant expansions (e.g., `expand_account` is already provided as `account_expanded`).
- Ensure `map_lines` is applied after `expand_store` to avoid conflicts.
- Monitor work_units: `expand_period`, `expand_store`, and `map_lines` each cost 1 work unit. Use remaining calls wisely.
- If `publish` is rejected, verify that `source_rows` meets all formatting and data requirements.

Current observations and environment feedback always override this skill.