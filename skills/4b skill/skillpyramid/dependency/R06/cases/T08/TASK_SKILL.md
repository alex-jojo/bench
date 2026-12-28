# Ledger Close: Aggregate Per Period/Store with Batch Preservation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform worksheet aggregation to produce per-period/store signed totals while preserving year-end adjustment batch entries as separate entries.

## Possible Strategies
1. **Index Account Relationships**: Use `index_accounts` to build an account index for mapping.
2. **Map Source Rows**: Apply `map_lines` to assign reporting lines to source rows using expanded store data.
3. **Aggregate Totals**: Use `aggregate` to generate store-level totals by period and store.
4. **Publish Results**: Submit the worksheet once all required outputs are materialized.

## Retrieved Lessons
- **Group-Oriented Workflow**: Expand period/store groups, index accounts, map lines, and aggregate totals in sequence.
- **Provisional Skill R10**: Confirm that `map_lines` requires `period_expanded`, `store_expanded`, and `account_index` for valid reporting-line assignment.
- **Provisional Skill R05**: Validate that `index_accounts` → `expand_store` → `map_lines` is optimal for generating `mapped_rows`.
- **Provisional Skill R07**: Use `index_accounts`, `map_lines`, and `aggregate` to produce `store_totals` with minimal calls.

## Execution Checklist
1. **Check for Account Index**: If `account_index` is missing, call `index_accounts` (costs 1 work unit).
2. **Map Source Rows**: Call `map_lines` (requires `account_index` and `store_expanded` from starting stock).
3. **Aggregate Totals**: Call `aggregate` (requires `mapped_rows` from step 2).
4. **Publish**: Call `publish` once `store_totals` is produced and no irreversible failures occur.

## Cautions
- **Avoid Reapplying Operations**: Do not re-use `expand_account` or `expand_period` if already applied.
- **Batch Preservation**: Ensure year-end batch entries remain unaggregated by avoiding `aggregate` on these rows.
- **Work Unit Management**: Use exactly 4 work units (index_accounts, map_lines, aggregate, publish).
- **Publication Validity**: Only publish when `store_totals` is present and no conflicting outputs (e.g., `store_totals` overwriting `source_rows`) exist.

Current observations and environment feedback always override this skill.