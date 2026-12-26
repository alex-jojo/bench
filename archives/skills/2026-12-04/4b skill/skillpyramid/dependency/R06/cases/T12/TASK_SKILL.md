# Map and Publish Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts while preserving year-end adjustment entries, including signed amounts. Publish the worksheet when the required output (`mapped_rows`) is generated.

## Possible Strategies
1. **Expand Store**: Open the store group to enable contextual mapping.
2. **Map Lines**: Assign reporting lines using the pre-existing `account_index` and `store_expanded`.
3. **Publish**: Submit the worksheet once `mapped_rows` is generated.

## Retrieved Lessons
- **tool-based-output-publication**: Apply a tool (e.g., `map_lines`) to generate the required output and publish it.
- **dependency-r06-r05**: Use `expand_store` and `map_lines` in sequence to produce `mapped_rows`.
- **dependency-r06-r20**: Preserve `source_rows` by ensuring it is not overwritten by `map_lines`. If `source_rows` is missing, it may be derived from the `base_worksheet`.

## Execution Checklist
1. **Expand Store**: Use `expand_store` to generate `store_expanded` (required for mapping).
2. **Map Lines**: Apply `map_lines` to assign reporting lines using `account_index` and `store_expanded`.
3. **Publish**: Submit the worksheet using `publish` once `mapped_rows` is present in `available_outputs`.

## Cautions
- Ensure `store_expanded` is available before applying `map_lines`.
- Avoid overwriting `source_rows` by verifying it remains intact or is derived from the `base_worksheet`.
- Confirm `mapped_rows` includes year-end adjustment entries with preserved signed amounts.
- Use only the tools listed in the current `action_space` (e.g., `expand_store`, `map_lines`, `publish`).

Current observations and environment feedback always override this skill.