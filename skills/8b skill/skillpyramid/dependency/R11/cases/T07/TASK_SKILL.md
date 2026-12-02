# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using pre-expanded groups and dictionary-based account indexing to fulfill the `mapped_rows` deliverable.

## Possible Strategies
1. Load the account dictionary to enable account indexing.
2. Build the account index linking source accounts to supplier keys.
3. Map lines to original postings using the indexed accounts.
4. Publish the worksheet with `mapped_rows` as the final output.

## Retrieved Lessons
- **load_dictionary → index_accounts → map_lines → publish** is optimal when expanded groups are available in `starting_stock`.
- Assumes `account_expanded` and `store_expanded` are already materialized to avoid redundant expansions.
- Requires `dictionary_attached` as a prerequisite for `index_accounts`.

## Execution Checklist
- **Check for missing prerequisites**: Confirm `dictionary_attached` is not in `available_outputs`. If missing, execute `load_dictionary`.
- **Index accounts**: Use `index_accounts` to create `account_index` after attaching the dictionary.
- **Map lines**: Apply `map_lines` to generate `mapped_rows` using the indexed accounts.
- **Publish**: Submit the worksheet with `mapped_rows` once confirmed in `available_outputs`.

## Cautions
- Missing `dictionary_attached` or `account_index` will block mapping and cause permanent failure.
- Avoid redundant expansions (e.g., `expand_account`) if `account_expanded` is already in `starting_stock`.
- Ensure `mapped_rows` appears in `available_outputs` before publishing to prevent validation errors.

Current observations and environment feedback always override this skill.