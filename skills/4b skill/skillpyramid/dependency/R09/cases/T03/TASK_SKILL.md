# Map Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account using the map_lines tool after loading the account dictionary.

## Possible Strategies
1. **Load the account dictionary** to enable mapping operations.
2. **Index accounts** to create a mapping between source accounts and supplier record keys.
3. **Apply map_lines** to assign reporting lines to source accounts.
4. **Publish** the worksheet once the deliverable is complete.

## Retrieved Lessons
- **Load the dictionary first**: The account dictionary must be attached to the workbook before mapping can occur (dependency-r09-r06).
- **Index accounts for mapping**: The `index_accounts` tool is required to link source accounts to supplier records (dependency-r09-r06).
- **Direct mapping via map_lines**: The `map_lines` tool directly produces `mapped_rows` without requiring intermediate aggregation or expansion steps (dependency-r09-r06).

## Execution Checklist
1. **Check for missing outputs**: Ensure `account_index` and `dictionary_attached` are available. If not, apply `index_accounts` and `load_dictionary`.
2. **Apply index_accounts**: Open the account group to generate `account_index`.
3. **Apply load_dictionary**: Attach the account dictionary to the workbook to enable mapping.
4. **Apply map_lines**: Assign reporting lines to source accounts, producing `mapped_rows`.
5. **Publish**: Submit the worksheet for delivery once `mapped_rows` is generated and the worksheet meets the target criteria.

## Cautions
- **Avoid redundant expansions**: Only expand groups (e.g., `expand_store`, `expand_period`) if explicitly required by the worksheet structure.
- **Check prerequisites**: Ensure `source_rows` are available before applying `map_lines`. If missing, the mapping operation will fail.
- **Single-use processing**: Once an operation is applied (e.g., `index_accounts`), it cannot be reused. Ensure all required steps are completed before publication.
- **Publication validation**: Only publish when the worksheet contains `mapped_rows` and meets the deliverable criteria.

Current observations and environment feedback always override this skill.