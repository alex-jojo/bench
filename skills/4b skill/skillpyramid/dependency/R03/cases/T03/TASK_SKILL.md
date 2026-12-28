# Assign Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account to generate the required output `mapped_rows`.

## Possible Strategies
1. **Apply `map_lines` directly** to the `source_rows` (assumed to be in the `base_worksheet`) to produce `mapped_rows`.
2. **Verify** that `mapped_rows` is generated after applying `map_lines`.
3. **Publish** the worksheet once `mapped_rows` is confirmed.

## Retrieved Lessons
- **tool-driven-output-generation**: Use `map_lines` directly to generate `mapped_rows` when `source_rows` are available.
- **dependency-r03-r20**: Ensure `source_rows` are present in the `base_worksheet` before applying `map_lines`.

## Execution Checklist
1. **Check if `source_rows` are available** (confirmed via `inspect` or starting_stock).
2. **Apply `map_lines`** to assign reporting lines to `source_rows`.
3. **Verify `mapped_rows` is produced** via `inspect`.
4. **Publish** the worksheet when `mapped_rows` is present and no irreparable failures occurred.

## Cautions
- Ensure `map_lines` is not already applied (single-use rule).
- Confirm `source_rows` are in the `base_worksheet` before applying the tool.
- If `source_rows` are missing, recheck the `base_worksheet` or expand groups (e.g., `expand_store`) to unlock them.
- Publication is only valid if `mapped_rows` is present and all dependencies are resolved.