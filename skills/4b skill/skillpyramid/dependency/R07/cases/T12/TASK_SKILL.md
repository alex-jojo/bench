# Map Postings to Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source account postings while preserving year-end adjustment entries. The deliverable is `mapped_rows`, which must include all original postings, including those from the year-end adjustment batch.

## Possible Strategies
1. **Expand Store**: Ensure `store_expanded` is available by applying `expand_store` if missing.
2. **Apply Map Lines**: Use `map_lines` with `account_index` and `dictionary_attached` to assign reporting lines.
3. **Publish**: Submit the worksheet when `mapped_rows` is generated and meets the target.

## Retrieved Lessons
- **dependency-r07-r05**: `map_lines` requires `account_index` and `source_rows`. The trajectory successfully used `index_accounts` and `expand_store` to achieve this.
- **group-expansion-preprocessing**: Expand groups (period, account, store) to materialize structured outputs for downstream processing.
- **hierarchical-data-processing-with-group-expansion**: Ensure expanded outputs (period_expanded, account_expanded, store_expanded) are available before mapping.

## Execution Checklist
1. **Check for `store_expanded`**: If missing, apply `expand_store` to generate it.
2. **Verify `account_index` and `dictionary_attached`**: These are already in the starting stock and are prerequisites for `map_lines`.
3. **Apply `map_lines`**: Use `account_index` and `dictionary_attached` to assign reporting lines to source postings.
4. **Publish**: Confirm `mapped_rows` is generated and meets the target deliverable before submitting.

## Cautions
- **Avoid Reapplying `map_lines`**: Once applied, reapplying voids the candidate and ends the order.
- **Preserve Year-End Entries**: Ensure the mapping logic does not alter or exclude year-end adjustment postings.
- **Check Resource Limits**: Use `inspect` to verify remaining work units and calls before proceeding.

Current observations and environment feedback always override this skill.