# Map Lines with Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-processing to deliver original postings with reporting lines assigned to each source account via mapped_rows output.

## Possible Strategies
Generate account index if missing, then apply mapping operation using existing expansions and base worksheet. Prioritize loading dictionary, indexing accounts, and mapping lines in sequence.

## Retrieved Lessons
- **dependency-r03-r06**: map_lines requires account index and base worksheet. Sequence: load_dictionary → index_accounts → map_lines.
- **dependency-r03-r17**: Ensure account index is generated before mapping operations.
- **dependency-r03-r15**: Mapping requires source rows with account index generation.

## Execution Checklist
1. Confirm `dictionary_attached` is present. If missing, apply `load_dictionary` to attach the account dictionary.
2. Confirm `account_index` is present. If missing, apply `index_accounts` to build the account index (requires `dictionary_attached`).
3. Apply `map_lines` to assign reporting lines to original postings (requires `account_index` and `source_rows`).
4. Verify `mapped_rows` appears in `available_outputs`.
5. Use `publish` to submit the completed worksheet.

## Cautions
- Avoid reusing operations already performed by supplier (e.g., if `account_expanded` or `store_expanded` were already processed).
- Confirm work_units availability before processing (requires 3 work units for load_dictionary, index_accounts, and map_lines).
- Do not apply `map_lines` without `account_index` (would void the candidate).
- If `source_rows` are missing, inspect worksheet state before proceeding.

Current observations and environment feedback always override this skill.