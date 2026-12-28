# Hierarchical Grouping and Aggregation for Period-Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process hierarchical data groups (period → account → store) to generate signed totals for publication, ensuring all required outputs are materialized in sequence.

## Possible Strategies
1. **Sequential Group Expansion**: Expand period, account, and store groups to materialize hierarchical structure.
2. **Dictionary and Line Mapping**: Use pre-loaded dictionaries and map reporting lines to ensure accurate aggregation.
3. **Aggregation**: Generate totals using the expanded groups and mapped lines.

## Retrieved Lessons
- **Hierarchical Grouping**: Expand groups in order (period → account → store) to avoid candidate voiding.
- **Dictionary Usage**: Leverage pre-attached dictionaries for accurate line mapping.
- **Aggregation**: Use `aggregate` to generate `store_totals` after all expansions and mappings.

## Execution Checklist
1. **Expand Period Group**: Use `expand_period` to materialize `period_expanded`.
2. **Expand Account Group**: Use `expand_account` to materialize `account_expanded`.
3. **Expand Store Group**: Use `expand_store` to materialize `store_expanded`.
4. **Map Reporting Lines**: Use `map_lines` to assign reporting lines to original postings.
5. **Aggregate Totals**: Use `aggregate` to generate `store_totals` based on expanded groups and mapped lines.
6. **Publish**: Submit the worksheet for publication once `store_totals` is validated.

## Cautions
- **Order Sensitivity**: Expansions must follow period → account → store to avoid invalidating candidates.
- **Prerequisite Checks**: Ensure `dictionary_attached` and `account_index` are available before mapping.
- **Single-Use Processing**: Reapplying tools like `expand_account` or `aggregate` voids the candidate.
- **Publication Validation**: Confirm `store_totals` meets criteria before submission; missing `source_rows` or misaligned groups can cause failure.

Current observations and environment feedback always override this skill.