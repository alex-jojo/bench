# Store Close Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data Aggregation with Group Expansion: Generate store-level totals per period and reporting line by expanding account, period, and store groups, mapping lines, and aggregating totals.

## Possible Strategies
1. **Group Expansion**: Sequentially expand store, period, and account groups to materialize grouping keys (store_expanded, period_expanded, account_expanded).
2. **Mapping**: Assign reporting lines to source postings via `map_lines`, generating `mapped_rows`.
3. **Aggregation**: Combine mapped data with grouping keys to produce totals (`store_totals`).
4. **Publication**: Submit worksheet for delivery once required outputs are present.

## Retrieved Lessons
- **sequential-group-expansion-mapping**: Expand store → period → account groups to ensure proper context for subsequent steps.
- **dependency-r10-r07**: Use `map_lines` after indexing and expanding accounts to assign reporting lines.
- **dependency-r10-r10**: Aggregate mapped data with grouping keys to produce store-level totals.

## Execution Checklist
1. **Expand Account Group**: Use `expand_account` to materialize `account_expanded` (prerequisite for `map_lines`).
2. **Expand Period Group**: Use `expand_period` to materialize `period_expanded` (prerequisite for `map_lines`).
3. **Expand Store Group**: Use `expand_store` to materialize `store_expanded` (prerequisite for `aggregate`).
4. **Map Lines**: Use `map_lines` with `dictionary_attached` to generate `mapped_rows` (requires `account_expanded` and `period_expanded`).
5. **Aggregate Totals**: Use `aggregate` with `mapped_rows` and grouping keys to produce `store_totals`.
6. **Publish**: Use `publish` once `store_totals` is available and all deliverable outputs are present.

## Cautions
- **Avoid Reapplying Operations**: Do not reapply tools already performed by the supplier or during this order.
- **Verify Prerequisites**: Ensure all required outputs (e.g., `account_expanded`, `period_expanded`) are present before proceeding.
- **Minimize Calls**: Use the fewest calls and work units, prioritizing operations that directly contribute to the deliverable.
- **Resource Constraints**: With only 5 work units, prioritize critical steps (e.g., expansion, mapping, aggregation) and avoid redundant operations.

Current observations and environment feedback always override this skill.