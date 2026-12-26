# Assign Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account using the `map_lines` tool, ensuring all prerequisites are met before publication.

## Possible Strategies
1. **Load Dictionary**: Confirm the `dictionary_attached` resource is available (already in starting_stock).
2. **Expand Groups**: Use `expand_account` and `expand_store` to expose account and store groups.
3. **Index Accounts**: Apply `index_accounts` to build the account index.
4. **Map Lines**: Use `map_lines` to assign reporting lines to source accounts.
5. **Publish**: Submit the worksheet once `mapped_rows` is generated.

## Retrieved Lessons
- **Expand Account/Store**: Required to expose groups needed for mapping (from `dependency-r07-r10`).
- **Index Accounts**: Critical for linking source accounts to supplier records (from `dependency-r07-r05`).
- **Map Lines**: Directly produces `mapped_rows`, the required output (from `dependency-r07-r10`).
- **Publication**: Triggers only when all prerequisites (e.g., `account_index`, `mapped_rows`) are met (from `tool-driven-output-materialization-and-publication-workflow`).

## Execution Checklist
1. **Check Dictionary**: Confirm `dictionary_attached` is available (already in starting_stock).
2. **Expand Account**: Apply `expand_account` to generate `account_expanded` (required for `index_accounts`).
3. **Expand Store**: Apply `expand_store` to generate `store_expanded` (required for mapping).
4. **Index Accounts**: Apply `index_accounts` to generate `account_index` (prerequisite for `map_lines`).
5. **Map Lines**: Apply `map_lines` to generate `mapped_rows` (required output).
6. **Publish**: Submit the worksheet using `publish` once `mapped_rows` is present.

## Cautions
- **Missing Source Rows**: Ensure `source_rows` are available before applying `map_lines`. If missing, expand groups to expose them.
- **Prerequisite Checks**: Avoid redundant operations (e.g., `expand_period` is not required for this task).
- **Work Unit Limits**: Use work units efficiently; avoid unnecessary steps.
- **Order Dependencies**: Follow the sequence `expand_account → expand_store → index_accounts → map_lines` to ensure compatibility.

Current observations and environment feedback always override this skill.