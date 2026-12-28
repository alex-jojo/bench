# Map Lines to Source Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform data mapping to generate source_rows containing original postings with period, store, source account, and signed amount details.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary if not already attached.
2. **Index Accounts**: Create an account index to link source accounts to supplier records.
3. **Expand Store**: Materialize store group expansion to enable mapping.
4. **Map Lines**: Assign reporting lines to original postings to generate mapped_rows.
5. **Publish**: Submit the worksheet when mapped_rows meet the deliverable criteria.

## Retrieved Lessons
- **Dictionary Attachment**: Use `load_dictionary` if `dictionary_attached` is missing (retrieved from dependency-r07-r05).
- **Account Indexing**: Apply `index_accounts` to generate `account_index` (retrieved from dependency-r07-r05).
- **Store Expansion**: Use `expand_store` to produce `store_expanded` (retrieved from group-expansion-preprocessing).
- **Mapping Sequence**: Apply `map_lines` after `index_accounts` and `expand_store` (retrieved from dependency-r07-r05).

## Execution Checklist
1. **Check Dictionary**: If `dictionary_attached` is missing, execute `load_dictionary`.
2. **Index Accounts**: Run `index_accounts` to generate `account_index`.
3. **Expand Store**: Execute `expand_store` to produce `store_expanded`.
4. **Map Lines**: Apply `map_lines` to generate `mapped_rows` (which serves as `source_rows`).
5. **Publish**: Confirm `mapped_rows` meet the target and execute `publish`.

## Cautions
- **Dictionary Dependency**: If `dictionary_attached` is missing, load it before indexing.
- **Store Expansion**: Ensure `store_expanded` is present before mapping.
- **Single-Use Processing**: Avoid reapplying tools already performed (e.g., `expand_store` after it’s been used).
- **Publication Check**: Only publish when `mapped_rows` (source_rows) are valid and all prerequisites are met.

Current observations and environment feedback always override this skill.