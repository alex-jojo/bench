# Map Year-End Adjustments

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts while preserving year-end adjustment batch entries, ensuring equal signed amounts remain intact.

## Possible Strategies
1. **Verify prerequisites**: Confirm `account_index` and `dictionary_attached` are available (already present in starting_stock).
2. **Apply mapping**: Use `map_lines` to assign reporting lines to source accounts.
3. **Validate preservation**: Ensure year-end adjustment entries remain unmodified and as separate entries.
4. **Publish deliverable**: Submit the worksheet after mapping is complete.

## Retrieved Lessons
- **Necessity of `map_lines`**: The trajectory confirms `map_lines` produces `mapped_rows` when preceded by `index_accounts` and `dictionary_attached` (retrieved from `dependency-r11-r05`).
- **Preservation of entries**: The success of `map_lines` in `dependency-r11-r10` shows it preserves year-end adjustments without modification.
- **Avoid `aggregate`**: `aggregate` is irrelevant here, as `map_lines` directly generates `mapped_rows` (from `dependency-r11-r17`).
- **Group expansion**: While `expand_period` or `expand_store` are not required, they are not needed for this task (from `group-expansion-and-publication`).

## Execution Checklist
- **Check availability**: Ensure `account_index` and `dictionary_attached` are present (already available in starting_stock).
- **Apply `map_lines`**: Execute `map_lines` to assign reporting lines to source accounts.
- **Validate output**: Confirm `mapped_rows` contains reporting lines for all source accounts, with year-end adjustments as separate entries.
- **Publish worksheet**: Use `publish` to submit the worksheet for the deliverable.

## Cautions
- **Avoid reapplying `map_lines`**: If `map_lines` has already been executed, do not reapply it to prevent irreversible failure.
- **Preserve year-end entries**: Ensure no operations modify year-end adjustment batch entries during mapping.
- **Check prerequisites**: If `source_rows` or `period_expanded` are missing, verify they are not required for this task (they are not).
- **Work unit constraints**: Use work units efficiently, as only 3 are available. Prioritize critical steps (e.g., `map_lines` and `publish`).