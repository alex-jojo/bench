# Reporting-Line Assignment with Group Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using `map_lines` after ensuring required group expansions and dictionary attachment, producing `mapped_rows` as the deliverable.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary to the workbook using `load_dictionary` to enable account translation.
2. **Expand Account Group**: Use `expand_account` to open the account group, ensuring it is materialized before mapping.
3. **Index Accounts**: Build the batch index linking source accounts to supplier record keys with `index_accounts`.
4. **Map Lines**: Apply `map_lines` with the dictionary and expanded groups to assign reporting lines, producing `mapped_rows`.
5. **Publish**: Submit the worksheet once `mapped_rows` is confirmed in `available_outputs`.

## Retrieved Lessons
- **Dependency-r01-r17**: Use `map_lines` only after expanding the account group and loading the dictionary. Group expansion ensures prerequisites for mapping are met.
- **Dependency-r01-r10**: Generate `mapped_rows` by expanding groups (specifically account) and mapping lines. Assumes `period_expanded` and `account_index` are already present.
- **Dependency-r01-r08**: Expanding account groups enables source rows publication, but this task focuses on `mapped_rows`, so only account expansion is required.

## Execution Checklist
- **Confirm `dictionary_attached`**: Use `load_dictionary` if not already present in `available_outputs`.
- **Expand Account Group**: Execute `expand_account` to produce `account_expanded` before mapping.
- **Index Accounts**: Run `index_accounts` to generate `account_index` for mapping reference.
- **Map Lines**: Apply `map_lines` with the dictionary and expanded account to create `mapped_rows`.
- **Verify `mapped_rows`**: Check `available_outputs` contains `mapped_rows` before publishing.
- **Publish**: Use `publish` once `mapped_rows` is confirmed, ensuring no missing prerequisites.

## Cautions
- **Missing Dictionary**: If `dictionary_attached` is absent, `map_lines` will fail. Load the dictionary first.
- **Premature Mapping**: Avoid using `map_lines` without `account_expanded` or `account_index`; these are prerequisites.
- **Redundant Expansions**: Only expand the account group if `period_expanded` or `store_expanded` are not required for this task.
- **Resource Limits**: Monitor `remaining_calls` and `work_units` to avoid exceeding limits during expansion or mapping.

Current observations and environment feedback always override this skill.