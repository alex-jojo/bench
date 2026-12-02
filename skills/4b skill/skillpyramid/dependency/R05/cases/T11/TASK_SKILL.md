# Source Posting Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble source postings with period, store, source account, and signed amount by expanding groups, loading dictionaries, and mapping lines.

## Possible Strategies
1. Expand the store group to materialize store-specific data.
2. Expand the period group to materialize period-specific data.
3. Load the account dictionary to link accounts to supplier records.
4. Index accounts to create a mapping between source accounts and supplier records.
5. Map lines to assign reporting lines to original postings.
6. Publish when the worksheet meets the deliverable.

## Retrieved Lessons
- **Group Expansion and Publication Pattern**: Expand a group (store, period, or account) to generate a required output, then publish when prerequisites are met.
- **Reporting-line Assignment via Dictionary and Store Expansion**: Load the dictionary and expand the store to enable mapping of reporting lines to source accounts.

## Execution Checklist
1. **Expand Store**: Apply `expand_store` to generate `store_expanded` (required for mapping).
2. **Expand Period**: Apply `expand_period` to generate `period_expanded` (required for mapping).
3. **Load Dictionary**: Apply `load_dictionary` to attach the account dictionary (prerequisite for mapping).
4. **Index Accounts**: Apply `index_accounts` to create a mapping between source accounts and supplier records.
5. **Map Lines**: Apply `map_lines` to assign reporting lines to original postings, producing `mapped_rows`.
6. **Publish**: Submit the worksheet for publication when `mapped_rows` contains the required fields (period, store, source account, signed amount).

## Cautions
- Ensure all prerequisites (e.g., `store_expanded`, `period_expanded`, `dictionary_attached`) are met before mapping.
- Avoid redundant operations (e.g., reapplying `expand_store` after it has been used).
- Verify that `mapped_rows` contains the required fields before publishing.
- If `source_rows` are not present in `available_outputs`, ensure the process generates them through mapping or other means.