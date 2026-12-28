# Map Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts while preserving year-end adjustment entries, leveraging the worksheet's existing indices and dictionaries.

## Possible Strategies
1. **Verify prerequisites**: Ensure `account_index` and `dictionary_attached` are available (already present in starting stock).
2. **Expand store group**: Use `expand_store` to unlock `source_rows` and `store_expanded` for mapping.
3. **Apply mapping**: Use `map_lines` to assign reporting lines to source accounts.
4. **Publish result**: Submit the worksheet once `mapped_rows` is produced.

## Retrieved Lessons
- **dependency-r05-r05**: Loading the dictionary and expanding the store before mapping ensures `mapped_rows` is generated correctly.
- **dependency-r05-r06**: `index_accounts`, `load_dictionary`, and `map_lines` in sequence reliably produce `mapped_rows`.
- **dependency-r05-r09**: `expand_store` followed by `index_accounts` is sufficient to generate `account_index` without additional expansions.

## Execution Checklist
1. **Check availability**: Confirm `account_index` and `dictionary_attached` are present (already in starting stock).
2. **Expand store group**: Call `expand_store` to unlock `source_rows` and `store_expanded` (required for mapping).
3. **Map lines**: Apply `map_lines` using `account_index` and `dictionary_attached` to assign reporting lines.
4. **Publish**: Submit the worksheet via `publish` once `mapped_rows` is generated, ensuring year-end adjustments remain unaltered.

## Cautions
- Avoid reprocessing already mapped rows to prevent redundant operations.
- Ensure year-end adjustment entries are not grouped with other postings; preserve their separate entries.
- Do not use `aggregate` or `expand_account/expand_period` unless explicitly required by the task.
- Verify that `mapped_rows` matches the target requirements before publication.

Current observations and environment feedback always override this skill.