# Ledger Close: Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Extract and format original postings from the base worksheet, ensuring each row includes period, store, source account, and signed amount.

## Possible Strategies
1. **Expand Account Group**: Access account data via `expand_account` to generate `account_expanded`.
2. **Expand Store Group**: Access store data via `expand_store` to generate `store_expanded`.
3. **Load Dictionary**: Attach the account dictionary via `load_dictionary` to enable account mapping.
4. **Index Accounts**: Build an account index via `index_accounts` to link accounts to supplier records.
5. **Map Lines**: Assign reporting lines via `map_lines` to structure postings into `mapped_rows`.
6. **Publish**: Submit the worksheet when `mapped_rows` meet the target deliverable.

## Retrieved Lessons
- **Account Expansion**: `expand_account` is critical for generating `account_expanded`, which is required for `index_accounts` (dependency-r07-r02).
- **Store Expansion**: `store_expanded` is a non-negotiable prerequisite for successful publication (dependency-r07-r18).
- **Mapping Sequence**: `map_lines` requires `account_index` and `source_rows`, both of which are available in the starting stock (dependency-r07-r05).
- **Dictionary Attachment**: `load_dictionary` must precede `index_accounts` to ensure account mapping is valid (dependency-r07-r06).

## Execution Checklist
1. **Check for `account_expanded`**: If missing, apply `expand_account` to generate it.
2. **Check for `store_expanded`**: If missing, apply `expand_store` to generate it.
3. **Load Dictionary**: If `dictionary_attached` is missing, apply `load_dictionary`.
4. **Index Accounts**: Apply `index_accounts` to build the account index.
5. **Map Lines**: Apply `map_lines` to assign reporting lines and produce `mapped_rows`.
6. **Publish**: Submit the worksheet when `mapped_rows` contain the required fields (period, store, source account, signed amount).

## Cautions
- **Redundant Operations**: Avoid reapplying tools like `expand_store` after it has been performed, as it voids the candidate.
- **Prerequisite Order**: Ensure `expand_account` and `load_dictionary` are applied before `index_accounts`.
- **Publication Requirements**: `store_expanded` must be present for publication to succeed.
- **Resource Constraints**: Use work units efficiently to avoid exceeding limits, as each tool application costs one work unit.

Current observations and environment feedback always override this skill.