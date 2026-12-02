# Period-Store Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate period-specific store totals by expanding period and store groups, mapping reporting lines, and aggregating data before publication.

## Possible Strategies
1. **Expand Period and Store Groups**: Use `expand_period` and `expand_store` to materialize grouping keys.
2. **Map Reporting Lines**: Apply `map_lines` after expansions to assign reporting lines.
3. **Aggregate Totals**: Use `aggregate` to produce `store_totals` by period/store combination.
4. **Publish**: Submit the worksheet once `store_totals` is generated and deliverable criteria are met.

## Retrieved Lessons
- **Group Expansion**: Expand only outermost groups (e.g., `expand_period` and `expand_store`) as per tool descriptions.
- **Mapping Dependency**: `map_lines` requires `dictionary_attached` (already present) and expanded period/store groups.
- **Aggregation Logic**: `aggregate` produces `store_totals` when `mapped_rows` and `dictionary_attached` are available.

## Execution Checklist
1. **Check Prerequisites**: Ensure `dictionary_attached` is present (already in starting_stock).
2. **Expand Period**: Run `expand_period` to generate `period_expanded`.
3. **Expand Store**: Run `expand_store` to generate `store_expanded`.
4. **Map Lines**: Execute `map_lines` using `period_expanded`, `store_expanded`, and `dictionary_attached`.
5. **Aggregate Totals**: Apply `aggregate` to produce `store_totals`.
6. **Publish**: Use `publish` once `store_totals` is generated and worksheet meets deliverable criteria.

## Cautions
- **Resource Constraints**: Prioritize essential expansions (period/store) to avoid redundant operations.
- **No Redundant Expansions**: Avoid re-expanding groups already materialized (e.g., `store_expanded`).
- **Work Unit Limit**: Use exactly 5 work units (expand_period, expand_store, map_lines, aggregate, publish).
- **Publication Check**: Ensure `store_totals` is explicitly generated before publishing.

Current observations and environment feedback always override this skill.