# Workflow-Driven Deliverable Resolution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve work orders requiring aggregated totals per period, store, and reporting line by sequentially expanding groups, mapping lines, and validating outputs.

## Possible Strategies
1. **Expand Period and Store Groups**: Use `expand_period` and `expand_store` to unlock grouping keys required for aggregation.
2. **Map Reporting Lines**: Apply `map_lines` after expanding groups to assign reporting lines to source postings.
3. **Aggregate Totals**: Use `aggregate` to produce `store_totals` by grouping on period and store.
4. **Validate and Publish**: Confirm `store_totals` meets deliverable criteria and trigger `publish`.

## Retrieved Lessons
- **Group Expansion**: `expand_period` and `expand_store` are critical for unlocking grouping keys (dependency-r12-r08).
- **Mapping Sequence**: `map_lines` requires period/store expansions and dictionary attachment (dependency-r12-r06).
- **Aggregation Logic**: `aggregate` produces `store_totals` when preceded by `map_lines` and dictionary loading (dependency-r12-r07).

## Execution Checklist
1. **Check for Required Outputs**: 
   - If `period_expanded` is missing, execute `expand_period`.
   - If `store_expanded` is missing, execute `expand_store`.
2. **Map Lines**: 
   - If `mapped_rows` is missing, run `map_lines` (requires `period_expanded` and `store_expanded`).
3. **Aggregate Totals**: 
   - If `store_totals` is missing, apply `aggregate` (requires `mapped_rows` and dictionary_attached).
4. **Publish**: 
   - Once `store_totals` is generated and meets deliverable criteria, use `publish`.

## Cautions
- **Work Unit Constraints**: Avoid redundant operations (e.g., re-expanding already expanded groups).
- **Prerequisite Checks**: Ensure `map_lines` is only applied after period/store expansions and dictionary attachment.
- **Publication Conditions**: `publish` is valid only when `store_totals` is present and meets the "signed totals per period, store, and reporting line" criteria.
- **Tool Order**: Follow `expand_period → expand_store → map_lines → aggregate` to avoid candidate voids.

Current observations and environment feedback always override this skill.