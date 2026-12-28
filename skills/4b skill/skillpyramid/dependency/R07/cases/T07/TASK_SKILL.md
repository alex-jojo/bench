# Map Lines with Source Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings by expanding store groups and applying mapping, ensuring the required output `mapped_rows` is produced.

## Possible Strategies
1. **Expand Store Group**: Access `source_rows` by expanding the store group using `expand_store`.
2. **Load Dictionary**: Attach the account dictionary via `load_dictionary` to enable account indexing.
3. **Index Accounts**: Build the account index using `index_accounts` to link source accounts to supplier records.
4. **Map Lines**: Apply `map_lines` to assign reporting lines to original postings.
5. **Publish**: Submit the worksheet for delivery once `mapped_rows` is generated.

## Retrieved Lessons
- **load_dictionary** must be applied before `index_accounts` to establish the account mapping (dependency-r07-r06).
- **index_accounts** and **expand_store** are required to generate `account_index` and `store_expanded`, which are prerequisites for `map_lines` (dependency-r07-r05, dependency-r07-r10).
- **store_expanded** is a non-negotiable prerequisite for successful publication (dependency-r07-r18).

## Execution Checklist
1. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary.
2. **Index Accounts**: Apply `index_accounts` to build the account index.
3. **Expand Store**: Execute `expand_store` to materialize `store_expanded`.
4. **Map Lines**: Run `map_lines` to generate `mapped_rows`.
5. **Publish**: Submit the worksheet using `publish` when `mapped_rows` is present.

## Cautions
- Ensure `store_expanded` is available before applying `map_lines` to avoid publication failures.
- Avoid reapplying operations on already processed data (e.g., `expand_store` after it has been performed).
- Verify that `account_index` and `store_expanded` are present before proceeding to `map_lines`.
- If `source_rows` are required as output, `map_lines` cannot be used as it replaces `source_rows` with `mapped_rows` (dependency-r07-r20).

Current observations and environment feedback always override this skill.