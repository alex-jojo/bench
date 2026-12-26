# Map Year-End Adjustments

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source postings in the year-end adjustment batch while preserving the batch's separate entries, including equal signed amounts.

## Possible Strategies
1. **Expand Account Group**: Use `expand_account` to generate `account_expanded` (required for mapping).
2. **Map Lines**: Apply `map_lines` with `account_index` and `dictionary_attached` to assign reporting lines.
3. **Publish**: Submit `mapped_rows` once all prerequisites are met.

## Retrieved Lessons
- **Sequential Group Expansion**: Follow `expand_store → expand_period → expand_account` to ensure context (though `store_expanded` and `period_expanded` are preloaded).
- **Mapping Dependency**: `map_lines` requires `account_expanded` and `account_index` (both available via `expand_account` and starting stock).

## Execution Checklist
1. **Check Account Expansion**: Confirm `account_expanded` is available. If not, call `expand_account`.
2. **Map Lines**: Use `map_lines` with `account_index` (from starting stock) and `dictionary_attached` (from starting stock) to generate `mapped_rows`.
3. **Publish**: Submit the worksheet via `publish` when `mapped_rows` is fully populated and year-end adjustments are preserved.

## Cautions
- **Preserve Batch Entries**: Ensure `map_lines` does not alter year-end adjustment entries (e.g., signed amounts).
- **Verify Batch Separation**: Confirm `mapped_rows` retains separate entries for the year-end adjustment batch.
- **No Redundant Expansions**: Avoid expanding `store` or `period` groups as they are already preloaded.
- **Work Unit Constraints**: Use minimal calls (expand_account + map_lines + publish = 3 calls).