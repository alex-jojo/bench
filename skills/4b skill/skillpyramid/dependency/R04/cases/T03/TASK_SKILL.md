# Assign Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts to generate `mapped_rows` for publication, following a sequence of group expansions, indexing, dictionary loading, and mapping.

## Possible Strategies
1. Expand the account group to materialize `account_expanded`.
2. Index accounts to create `account_index`.
3. Load the account dictionary to enable mapping.
4. Map lines to assign reporting lines and produce `mapped_rows`.
5. Publish the worksheet once all prerequisites are met.

## Retrieved Lessons
- **group-expansion-for-publication**: Expand store, account, and period groups in sequence to generate required outputs.
- **publication-pipeline-coordination**: Coordinate group expansions, dictionary loading, and mapping in a fixed order.
- **publication-preparation-framework**: Validate expanded outputs and processed data before publication.
- **dependency-r04-r06**: Confirm that `index_accounts`, `load_dictionary`, and `map_lines` in sequence reliably produce `mapped_rows`.

## Execution Checklist
1. **Expand Account Group**: Apply `expand_account` to generate `account_expanded` (required for `index_accounts`).
2. **Index Accounts**: Use `index_accounts` to create `account_index` (prerequisite for `map_lines`).
3. **Load Dictionary**: Execute `load_dictionary` to attach the account dictionary (required for `map_lines`).
4. **Map Lines**: Run `map_lines` to assign reporting lines and produce `mapped_rows` (required output).
5. **Publish**: Submit the worksheet using `publish` once `mapped_rows` is confirmed in `available_outputs`.

## Cautions
- Ensure `account_expanded` is present before applying `index_accounts`.
- Avoid reapplying `index_accounts` or `map_lines` after failure, as they are single-use operations.
- Verify that `dictionary_attached` is present before attempting `map_lines`.
- If `mapped_rows` is not generated after `map_lines`, the order of steps may need adjustment.
- Current environment feedback always overrides this skill.