# Map Lines for Reporting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts while preserving year-end adjustment entries, ensuring the worksheet meets the target output of `mapped_rows`.

## Possible Strategies
1. Leverage the pre-existing `account_index` and `dictionary_attached` to map source accounts to reporting lines.
2. Apply the `map_lines` tool to generate `mapped_rows` directly, as it is the only tool explicitly designed for this purpose.
3. Verify that year-end adjustments are preserved by ensuring no operations alter the original postings.

## Retrieved Lessons
- **map_lines**: Directly produces `mapped_rows` when `account_index` and `dictionary_attached` are available.
- **account_index**: Provides the necessary linkage between source accounts and reporting lines.
- **dictionary_attached**: Ensures mapping logic is correctly applied, as confirmed in successful trajectories.

## Execution Checklist
1. **Confirm Prerequisites**: Ensure `account_index` and `dictionary_attached` are present in available_outputs (they are in starting_stock).
2. **Apply `map_lines`**: Use the `map_lines` tool to assign reporting lines to source accounts, generating `mapped_rows`.
3. **Validate Output**: Check that `mapped_rows` is produced and that year-end adjustment entries remain unaltered.
4. **Publish**: Submit the worksheet for publication once `mapped_rows` is confirmed.

## Cautions
- **Preserve Year-End Adjustments**: Ensure the mapping process does not modify the original postings or their signed amounts.
- **Avoid Redundant Operations**: Do not expand `account_expanded` or `store_expanded` unless required, as they are not necessary for this task.
- **Single-Use Processing**: Apply `map_lines` only once, as it is single-use and voids the candidate if re-applied.
- **Check Prerequisites**: Verify that `account_index` and `dictionary_attached` are available before proceeding to avoid voiding the candidate.

Current observations and environment feedback always override this skill.