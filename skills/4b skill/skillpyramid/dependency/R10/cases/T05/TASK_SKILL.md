# Reporting-Line Mapping for Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account to generate the required `mapped_rows` output for the work order.

## Possible Strategies
1. **Load Account Dictionary**: Use the pre-loaded `dictionary_attached` to map source accounts to supplier records.
2. **Index Accounts**: Build an account index (`index_accounts`) to link source accounts to supplier record keys.
3. **Expand Account Group**: Open the account group (`expand_account`) to materialize account-level data.
4. **Map Lines**: Assign reporting lines to source postings via `map_lines`.
5. **Publish**: Submit the worksheet for delivery once `mapped_rows` is produced.

## Retrieved Lessons
- **Load Dictionary**: The `dictionary_attached` is preloaded, eliminating the need for `load_dictionary`.
- **Indexing and Expansion**: `index_accounts` and `expand_account` are required to prepare account data for mapping.
- **Mapping Workflow**: `map_lines` must follow `index_accounts` and `expand_account` to ensure correct line assignment.
- **Publication**: `publish` is valid only when `mapped_rows` is explicitly present in `available_outputs`.

## Execution Checklist
1. **Verify Dictionary**: Confirm `dictionary_attached` is available (preloaded from starting stock).
2. **Index Accounts**: Execute `index_accounts` to build the account index (`account_index`).
3. **Expand Account**: Run `expand_account` to materialize account group data (`account_expanded`).
4. **Map Lines**: Apply `map_lines` to assign reporting lines to source postings, producing `mapped_rows`.
5. **Publish**: Use `publish` to submit the worksheet once `mapped_rows` is confirmed in `available_outputs`.

## Cautions
- **Prerequisite Checks**: Ensure `index_accounts` and `expand_account` are completed before `map_lines` to avoid invalid outputs.
- **Resource Limits**: Use `release_candidates` and `work_units` efficiently to avoid premature failure.
- **No Redundant Expansions**: `expand_store` and `expand_period` are not required as `store_expanded` is already in starting stock.
- **Failure Handling**: If `mapped_rows` is not generated, recheck the sequence of `index_accounts` → `expand_account` → `map_lines`.

Current observations and environment feedback always override this skill.