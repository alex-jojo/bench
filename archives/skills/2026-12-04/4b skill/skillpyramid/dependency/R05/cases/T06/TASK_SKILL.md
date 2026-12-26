# Group Expansion and Aggregation for Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals per period and reporting line by expanding period and store groups, mapping reporting lines, and aggregating results.

## Possible Strategies
1. **Expand Groups**: Use `expand_period` and `expand_store` to materialize period_expanded and store_expanded.
2. **Load Dictionary**: Apply `load_dictionary` to attach the account dictionary.
3. **Map Lines**: Use `map_lines` to assign reporting lines to source rows.
4. **Aggregate Totals**: Apply `aggregate` to produce store_totals.
5. **Publish**: Submit the worksheet for publication once store_totals is generated.

## Retrieved Lessons
- **Group Expansion**: Expand period and store groups to enable mapping and aggregation (dependency-r05-r05).
- **Dictionary Attachment**: Load the dictionary before mapping lines (dependency-r05-r05).
- **Aggregation Logic**: Use `aggregate` with period and store grouping keys to produce store_totals (dependency-r05-r07).

## Execution Checklist
1. **Check for Missing Outputs**: Verify that `period_expanded` and `store_expanded` are available. If not, apply `expand_period` and `expand_store`.
2. **Load Dictionary**: Execute `load_dictionary` to attach the account dictionary.
3. **Map Lines**: Apply `map_lines` to assign reporting lines using `store_expanded` and `dictionary_attached`.
4. **Aggregate Totals**: Use `aggregate` to produce `store_totals` with period and store grouping keys.
5. **Publish**: Submit the worksheet for publication once `store_totals` is generated and the deliverable is met.

## Cautions
- **Prerequisite Checks**: Ensure `dictionary_attached` and `store_expanded` are present before mapping or aggregating.
- **Single-Use Tools**: Avoid reusing `expand_period`, `expand_store`, or `load_dictionary` once completed.
- **Resource Constraints**: Use remaining work units efficiently, as each operation consumes one unit.
- **Publication Condition**: Only publish when `store_totals` is present and the worksheet meets the deliverable criteria.

Current observations and environment feedback always override this skill.