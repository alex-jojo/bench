# Source Posting Mapping and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data mapping and validation to ensure original postings include period, store, source account, and signed amount details, then publish the worksheet when the deliverable is complete.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary to enable mapping of reporting lines.
2. **Map Lines**: Assign reporting lines to original postings, ensuring required fields are included.
3. **Publish**: Submit the worksheet for delivery once all required outputs are materialized.

## Retrieved Lessons
- **load_dictionary must precede map_lines** to attach the account dictionary, enabling mapping of reporting lines.
- **map_lines** produces **mapped_rows**, which are the required **source_rows** for the deliverable.
- **publish** is triggered once **mapped_rows** (source_rows) are validated against the target criteria.

## Execution Checklist
1. **Check Dictionary Attachment**: Ensure `dictionary_attached` is present (via `load_dictionary`).
2. **Map Lines**: Execute `map_lines` to assign reporting lines to original postings, including period, store, account, and signed amount.
3. **Validate Output**: Confirm the worksheet contains `source_rows` with the required fields.
4. **Publish**: Submit the worksheet using `publish` when the deliverable meets the target criteria.

## Cautions
- **Prerequisite Check**: `load_dictionary` must be called before `map_lines` to avoid invalid mapping.
- **Single-Use Processing**: Applying an operation already performed (e.g., `map_lines` after `dictionary_attached`) voids the candidate.
- **Minimal Calls**: Use the fewest tools (e.g., skip unnecessary expansions like `expand_account` since `account_expanded` is already in starting stock).
- **Environment Feedback**: Current observations override the skill; adapt steps if `source_rows` are not generated as expected.

Current observations and environment feedback always override this skill.