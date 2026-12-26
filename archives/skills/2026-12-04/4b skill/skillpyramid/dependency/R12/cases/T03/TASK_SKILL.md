# Assign Reporting Lines to Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts through sequential tool application, ensuring prerequisite outputs are available and minimal tool calls are used.

## Possible Strategies
1. **Load Account Dictionary**: Use `load_dictionary` to attach the account dictionary, which is required for mapping.
2. **Index Accounts**: Execute `index_accounts` to build the account index if it's missing.
3. **Map Lines**: Apply `map_lines` to assign reporting lines after dictionary attachment.
4. **Publish**: Submit the worksheet once `mapped_rows` is generated.

## Retrieved Lessons
- **load_dictionary must precede map_lines** to ensure the mapping tool has access to the account dictionary.
- **index_accounts** is required if `account_index` is missing, as it builds the necessary linkage between source accounts and supplier records.
- **map_lines** requires `source_rows` (implied by the base worksheet) to function correctly.

## Execution Checklist
1. **Check for `dictionary_attached`**: If missing, call `load_dictionary`.
2. **Check for `account_index`**: If missing, call `index_accounts`.
3. **Call `map_lines`**: Assign reporting lines to source accounts using the attached dictionary.
4. **Publish**: Submit the worksheet for delivery once `mapped_rows` is produced.

## Cautions
- **Prerequisite Checks**: Ensure `dictionary_attached` and `account_index` are available before calling `map_lines`.
- **Avoid Redundancy**: Do not reapply tools to already processed outputs (e.g., `aggregate` or `expand` if unnecessary).
- **Minimal Calls**: Use only the required tools (e.g., skip `expand_account`/`expand_store` if not needed).
- **Source Rows**: Confirm `source_rows` is available in the base worksheet; if not, the task cannot proceed.

Current observations and environment feedback always override this skill.