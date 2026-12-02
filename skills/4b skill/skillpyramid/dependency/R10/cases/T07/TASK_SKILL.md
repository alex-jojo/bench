# Assign Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using the worksheet's available tools and pre-loaded resources to produce `mapped_rows`.

## Possible Strategies
1. **Load the account dictionary** to establish mapping relationships.
2. **Expand the account group** to materialize account-specific data.
3. **Index accounts** using the dictionary to link source accounts to supplier records.
4. **Map lines** to assign reporting lines to each source posting.
5. **Publish** the worksheet once `mapped_rows` is generated.

## Retrieved Lessons
- **Sequential-group-expansion-mapping**: Requires expanding store → period → account groups, then indexing and mapping.
- **dependency-r10-r07**: Validates the sequence `index_accounts → map_lines → publish` for reporting-line assignment.

## Execution Checklist
1. **Check if `dictionary_attached` is available**. If not, execute `load_dictionary`.
2. **Verify `account_expanded` is present**. If missing, run `expand_account`.
3. **Ensure `account_index` is available**. If not, perform `index_accounts`.
4. **Execute `map_lines`** to generate `mapped_rows`.
5. **Confirm `mapped_rows` is present** and all prerequisites are met before calling `publish`.

## Cautions
- Avoid reapplying operations already performed by the supplier or during this order (e.g., `expand_account` if `account_expanded` is already available).
- Ensure `dictionary_attached` is loaded before indexing or mapping.
- Do not skip `index_accounts` if `dictionary_attached` is missing.
- Publish only when `mapped_rows` is explicitly present in `available_outputs`.
- Use `inspect` to verify intermediate outputs (e.g., `account_index`, `mapped_rows`) before proceeding.