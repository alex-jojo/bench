# Mapping Source Rows to Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using the base worksheet and required tools, ensuring the final output is `mapped_rows`.

## Possible Strategies
1. **Load the account dictionary** to attach the dictionary (`dictionary_attached`) if not already present.
2. **Expand the account group** to generate `account_expanded`.
3. **Expand the store group** to generate `store_expanded` (since it is missing from the starting stock).
4. **Apply `map_lines`** to assign reporting lines to source accounts, producing `mapped_rows`.
5. **Publish** the worksheet once all prerequisites are met.

## Retrieved Lessons
- **Hierarchical Data Processing**: Expand period, store, and account groups in sequence to materialize required outputs.
- **Dictionary Attachment**: Use `load_dictionary` to attach the account dictionary when it is missing.
- **Mapping Workflow**: `map_lines` directly produces `mapped_rows` when `dictionary_attached` and `account_expanded` are available.

## Execution Checklist
- **Check for `dictionary_attached`**: If missing, execute `load_dictionary`.
- **Check for `account_expanded`**: If missing, execute `expand_account`.
- **Check for `store_expanded`**: If missing, execute `expand_store`.
- **Execute `map_lines`**: Assign reporting lines to source accounts.
- **Publish**: Submit the worksheet for publication once `mapped_rows` is generated.

## Cautions
- **Prerequisite Validation**: Ensure `dictionary_attached` and `account_expanded` are present before applying `map_lines`.
- **Single-Use Rule**: Do not reuse operations already performed (e.g., `expand_account` or `load_dictionary`).
- **Resource Efficiency**: Minimize calls by avoiding redundant operations (e.g., `aggregate` or `index_accounts`).
- **Store Expansion**: `store_expanded` is required for the task, so ensure it is expanded even if it is not in the starting stock.

Current observations and environment feedback always override this skill.