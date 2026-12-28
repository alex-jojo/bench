# Assign Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account by mapping original postings using the account dictionary, ensuring the worksheet meets the deliverable criteria.

## Possible Strategies
1. **Load the Account Dictionary**: Use `load_dictionary` to attach the account dictionary, which is necessary for mapping.
2. **Map Lines**: Apply `map_lines` to assign reporting lines to original postings.
3. **Publish**: Submit the worksheet once `mapped_rows` is generated.

## Retrieved Lessons
- **dependency-r05-r06**: Requires `index_accounts`, `load_dictionary`, and `map_lines` in sequence to generate `mapped_rows`.
- **dependency-r05-r08**: Expanding account, period, and store groups is sufficient when starting stock includes `base_worksheet`, `account_index`, and `dictionary_attached`.

## Execution Checklist
1. **Check for Dictionary**: If `dictionary_attached` is missing, call `load_dictionary`.
2. **Index Accounts**: If `account_index` is missing, call `index_accounts`.
3. **Map Lines**: Apply `map_lines` to assign reporting lines to source accounts.
4. **Publish**: Submit the worksheet once `mapped_rows` is produced.

## Cautions
- Ensure the account dictionary is loaded before mapping to avoid errors.
- Avoid reapplying operations already performed by the supplier.
- Verify that `mapped_rows` is present before publishing to meet deliverable criteria.
- If `store_expanded` is missing, consider expanding the store group (`expand_store`) to ensure necessary context is available.

Current observations and environment feedback always override this skill.