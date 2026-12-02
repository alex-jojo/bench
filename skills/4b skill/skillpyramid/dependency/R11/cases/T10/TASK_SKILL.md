# Group Expansion and Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Orchestrate deliverables that require expanding a specific group (account, store, or period) and publishing the worksheet to meet target outputs, ensuring minimal processing and valid workflow.

## Possible Strategies
1. Expand the period group using `expand_period` to materialize `period_expanded`.
2. Expand the store group using `expand_store` to materialize `store_expanded`.
3. Assign reporting lines using `map_lines` to generate `mapped_rows`.
4. Aggregate totals using `aggregate` to produce `store_totals`.
5. Publish the worksheet to finalize the deliverable.

## Retrieved Lessons
- **Group Expansion**: Use `expand_period` and `expand_store` to expose groups and generate required outputs.
- **Mapping Lines**: Apply `map_lines` after `index_accounts` and `expand_period` to assign reporting lines.
- **Aggregation**: Use `aggregate` to produce totals for grouping keys (e.g., period and store).

## Execution Checklist
1. **Expand Period**: Use `expand_period` to open the period group. Ensure `period_expanded` is available.
2. **Expand Store**: Use `expand_store` to open the store group. Ensure `store_expanded` is available.
3. **Map Lines**: Apply `map_lines` to assign reporting lines. Confirm `dictionary_attached` and `account_index` are present.
4. **Aggregate Totals**: Use `aggregate` to produce `store_totals` with valid grouping keys.
5. **Publish**: Submit the worksheet via `publish` after confirming `store_totals` is present and no conflicting operations have invalidated the worksheet.

## Cautions
- Ensure group expansions (`expand_period`, `expand_store`) are performed before aggregation.
- Avoid redundant operations that consume work units.
- Verify that all prerequisites (e.g., `dictionary_attached`, `account_index`) are available before mapping lines.
- Publication is only valid when `store_totals` is present and no conflicting operations have voided the worksheet.

Current observations and environment feedback always override this skill.