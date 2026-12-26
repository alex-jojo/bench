# Generate and Publish Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals by expanding store groups, mapping lines, aggregating, and publishing the result to meet the deliverable of "one signed total per period, store and reporting line."

## Possible Strategies
1. **Expand Store Group**: Open the store group to access `store_expanded` for contextual mapping.
2. **Map Lines**: Assign reporting lines to source accounts using `map_lines` to generate `mapped_rows`.
3. **Aggregate**: Use `aggregate` to produce `store_totals` by grouping on period and store.
4. **Publish**: Submit the worksheet for delivery once `store_totals` is generated.

## Retrieved Lessons
- **Expand Store First**: `store_expanded` is required for mapping lines, so `expand_store` must be applied before `map_lines`.
- **Tool-Based Publication**: Use `aggregate` to generate `store_totals` and `publish` to submit the result, as confirmed by `tool-based-output-publication`.
- **Preserve Source Rows**: While not directly required here, ensure no operations overwrite critical outputs like `source_rows` (though this task focuses on `store_totals`).

## Execution Checklist
1. **Check for `store_expanded`**: If missing, apply `expand_store` to open the store group.
2. **Apply `map_lines`**: Assign reporting lines to source accounts, ensuring `mapped_rows` is generated.
3. **Apply `aggregate`**: Produce `store_totals` by grouping on period and store.
4. **Publish**: Submit the worksheet using `publish` once `store_totals` is present in `available_outputs`.

## Cautions
- **Prerequisite Checks**: Ensure `store_expanded` is available before applying `map_lines`. If `store_expanded` is missing, `expand_store` must be called first.
- **Single-Use Processing**: Avoid reapplying operations already performed (e.g., `expand_store` or `map_lines`).
- **Publication Condition**: `publish` is only valid when `store_totals` is present in `available_outputs`.
- **Work Unit Management**: Use work units efficiently, as each operation consumes one unit.

Current observations and environment feedback always override this skill.