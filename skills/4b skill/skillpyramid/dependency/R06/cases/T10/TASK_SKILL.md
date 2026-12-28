# Ledger Close Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process worksheet data to generate store-level totals per period and reporting line, leveraging existing indexes and dictionaries to minimize calls.

## Possible Strategies
1. **Expand Period and Store Groups**: Materialize period and store groups to enable grouping and aggregation.
2. **Map Reporting Lines**: Assign reporting lines using the existing account index and dictionary.
3. **Aggregate Totals**: Use aggregation to produce store-level totals grouped by period and reporting line.
4. **Publish Results**: Submit the finalized worksheet when all required outputs are generated.

## Retrieved Lessons
- **Group-Oriented Workflow**: Expand period/store groups first to enable downstream processing (group-oriented-workflow-for-worksheet-preparation).
- **Mapping Logic**: Map lines require period_expanded, store_expanded, and account_index (dependency-r06-r10).
- **Aggregation Strategy**: Use `aggregate` after mapping to generate store_totals (dependency-r06-r07).

## Execution Checklist
1. **Expand Period Group**: Use `expand_period` to generate `period_expanded` (required for mapping).
2. **Expand Store Group**: Use `expand_store` to generate `store_expanded` (required for mapping).
3. **Map Reporting Lines**: Apply `map_lines` with `account_index` and `store_expanded` to produce `mapped_rows`.
4. **Aggregate Totals**: Run `aggregate` to generate `store_totals` (grouped by period and store).
5. **Publish**: Use `publish` once `store_totals` are confirmed in available_outputs.

## Cautions
- **Order Matters**: Expand period and store groups before mapping or aggregation.
- **Work Unit Limits**: Each operation consumes one work unit; plan steps to avoid exceeding remaining calls (5).
- **Irreversibility**: Once expanded or indexed, these operations cannot be repeated.
- **Conflict Avoidance**: Ensure no overlapping aggregations or mappings that could invalidate `store_totals`.

Current observations and environment feedback always override this skill.