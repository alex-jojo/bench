# Source Posting Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Transform base worksheet data into required source_rows by expanding necessary groups, mapping lines, and publishing when conditions are met.

## Possible Strategies
1. Expand store and account groups to materialize period, store, and account details.
2. Load the account dictionary to enable mapping.
3. Index accounts and map lines to assign reporting lines with required fields.
4. Publish when source_rows are fully realized.

## Retrieved Lessons
- **Group Expansion**: Use `expand_store` to get `store_expanded` (required for mapping).
- **Dictionary Mapping**: Load `load_dictionary` before `map_lines` to ensure accurate mapping.
- **Sequence Validation**: Follow `index_accounts` → `expand_account` → `map_lines` to generate `mapped_rows`.

## Execution Checklist
1. **Expand Store**: Apply `expand_store` to materialize store details (required for mapping).
2. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary.
3. **Index Accounts**: Run `index_accounts` to build the batch index.
4. **Expand Account**: Apply `expand_account` to get `account_expanded`.
5. **Map Lines**: Use `map_lines` to assign reporting lines with period, store, account, and signed amount.
6. **Publish**: Submit the worksheet for publication once `source_rows` are fully realized.

## Cautions
- Avoid redundant expansions (e.g., `expand_period` is already in starting_stock).
- Ensure `dictionary_attached` is loaded before `map_lines`.
- Monitor work unit consumption to avoid resource exhaustion.
- If `source_rows` are not fully realized, recheck prerequisite outputs before publishing.