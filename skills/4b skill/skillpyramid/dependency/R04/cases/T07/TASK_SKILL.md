# Mapping Source Postings to Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using the `map_lines` tool after confirming the base worksheet and account expansion are present.

## Possible Strategies
1. Confirm the base worksheet and account expansion are available.
2. Load the account dictionary if not already attached.
3. Apply `map_lines` to generate `mapped_rows`.
4. Validate `mapped_rows` meets the required output.
5. Publish when the worksheet satisfies the deliverable.

## Retrieved Lessons
- **map_lines**: Directly maps postings to lines after account expansion.
- **group-expansion-and-publication-workflow**: Ensures group expansions (store, account, period) are materialized before processing.

## Execution Checklist
1. **Check for dictionary attachment**: If `dictionary_attached` is not present, call `load_dictionary` to attach the account dictionary.
2. **Confirm base worksheet and account expansion**: Ensure `base_worksheet` and `account_expanded` are available (already present in starting_stock).
3. **Apply map_lines**: Execute `map_lines` to assign reporting lines to source postings.
4. **Verify mapped_rows**: Confirm `mapped_rows` is generated and meets the required output.
5. **Publish**: Submit the worksheet for delivery when `mapped_rows` is validated.

## Cautions
- **Dictionary dependency**: `load_dictionary` must be called if the account dictionary is missing, as it is required for mapping.
- **Prerequisite checks**: Ensure `account_expanded` is available before applying `map_lines`.
- **Work unit constraints**: Monitor remaining work units to avoid irreversible failures.
- **Publication criteria**: Only publish when `mapped_rows` is confirmed and the worksheet meets the deliverable.