# Map Lines for Year-End Adjustment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings while preserving year-end adjustment batch entries, ensuring the worksheet meets the deliverable of "mapped_rows".

## Possible Strategies
1. **Verify Prerequisites**: Confirm that `account_index` and `dictionary_attached` are available (already present in starting_stock).
2. **Apply Mapping**: Use `map_lines` to assign reporting lines to source accounts, leveraging the existing `account_index` and `dictionary_attached`.
3. **Validate Output**: Ensure `mapped_rows` is produced and matches the task requirements.
4. **Publish**: Submit the worksheet for delivery once all required outputs are validated.

## Retrieved Lessons
- **group-expansion-for-publication**: Validate group expansions (store, account, period) are correctly materialized before mapping.
- **publication-pipeline-coordination**: Follow the sequence of loading the dictionary and applying mapping after index construction.
- **publication-preparation-framework**: Confirm that `mapped_rows` is generated and that publication is triggered upon successful validation.

## Execution Checklist
1. **Check Availability**: Ensure `account_index` and `dictionary_attached` are present in `available_outputs` (confirmed by starting_stock).
2. **Apply `map_lines`**: Use the `map_lines` tool to assign reporting lines to source accounts. This operation requires the `account_index` and `dictionary_attached` outputs.
3. **Verify `mapped_rows`**: Confirm that `mapped_rows` is generated and contains the original postings with assigned reporting lines, preserving year-end adjustments.
4. **Publish**: Use the `publish` tool to submit the worksheet for delivery once all required outputs are validated.

## Cautions
- **Preserve Year-End Adjustments**: Ensure that the mapping process does not alter the signed amounts or separate entries of the year-end adjustment batch.
- **Avoid Redundant Processing**: Do not reapply `map_lines` if `mapped_rows` is already present, as this would void the candidate and end the order.
- **Single-Use Operations**: Once `map_lines` is applied, it cannot be reapplied, so ensure it is executed only once.
- **Missing Prerequisites**: If `dictionary_attached` is missing, the `map_lines` operation will fail, voiding the candidate and ending the order.

Current observations and environment feedback always override this skill.