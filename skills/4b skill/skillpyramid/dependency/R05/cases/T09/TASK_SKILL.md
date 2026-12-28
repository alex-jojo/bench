# Source Posting Extraction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Extract original postings with period, store, source account, and signed amount details from a worksheet by expanding account, period, and store groups, mapping lines, and publishing the final output.

## Possible Strategies
1. **Expand Groups**: Use `expand_account`, `expand_period`, and `expand_store` to access grouped data.
2. **Load Dictionary**: Apply `load_dictionary` to attach the account dictionary for mapping.
3. **Map Lines**: Use `map_lines` to assign reporting lines to original postings.
4. **Publish**: Submit the worksheet once `source_rows` contains the required details.

## Retrieved Lessons
- **Group Expansion**: Expand account, period, and store groups to unlock data (dependency-r05-r08).
- **Dictionary Loading**: Load the account dictionary (`load_dictionary`) to enable accurate mapping (dependency-r05-r19).
- **Mapping Lines**: Use `map_lines` to structure output with reporting lines (dependency-r05-r05).
- **Publication Requirements**: Ensure `source_rows` includes period, store, source account, and signed amount before publishing (dependency-r05-r01).

## Execution Checklist
1. **Expand Account Group**: Apply `expand_account` to open the account group.
2. **Expand Period Group**: Apply `expand_period` to open the period group.
3. **Expand Store Group**: Apply `expand_store` to open the store group.
4. **Load Account Dictionary**: Use `load_dictionary` to attach the account dictionary.
5. **Map Lines**: Apply `map_lines` to assign reporting lines to original postings.
6. **Verify Output**: Confirm `source_rows` contains one original posting per row with period, store, source account, and signed amount.
7. **Publish**: Execute `publish` to submit the worksheet for delivery.

## Cautions
- **Single-Use Processing**: Avoid reapplying expansion tools (e.g., `expand_account`) after they’ve been used.
- **Prerequisite Checks**: Ensure `load_dictionary` is applied before `map_lines`.
- **Output Validation**: Verify `source_rows` meets the target criteria (period, store, account, amount) before publishing.
- **Work Unit Constraints**: Use work units efficiently to avoid exceeding limits.
- **Environment Feedback**: Current observations and tool availability override this skill; adapt steps if unexpected outputs arise.

Current observations and environment feedback always override this skill.