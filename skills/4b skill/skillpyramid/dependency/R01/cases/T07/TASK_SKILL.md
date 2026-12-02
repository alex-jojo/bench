# Assign Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account in the base worksheet to generate the required output `mapped_rows` and submit the worksheet for publication.

## Possible Strategies
1. **Expand Account Group**: Use `expand_account` to materialize the account group if `account_expanded` is missing.
2. **Attach Dictionary**: Use `load_dictionary` to attach the account dictionary if `dictionary_attached` is missing.
3. **Map Lines**: Apply `map_lines` to assign reporting lines to source accounts, producing `mapped_rows`.
4. **Publish**: Submit the worksheet for publication once `mapped_rows` is generated and all prerequisites are met.

## Retrieved Lessons
- **`expand_account` is required** to expose account data for mapping (dependency-r01-r05).
- **`load_dictionary` is necessary** for mapping lines to ensure the dictionary is available (dependency-r01-r05).
- **`map_lines` directly produces `mapped_rows`** when `account_expanded` and `dictionary_attached` are present (dependency-r01-r05).
- **Publication is valid** when `mapped_rows` is available and the worksheet meets deliverable criteria (dependency-r01-r05).

## Execution Checklist
1. **Check for `account_expanded`**: If missing, apply `expand_account` to materialize the account group.
2. **Check for `dictionary_attached`**: If missing, use `load_dictionary` to attach the account dictionary.
3. **Apply `map_lines`**: Assign reporting lines to source accounts using the base worksheet.
4. **Publish**: Submit the worksheet for publication once `mapped_rows` is generated.

## Cautions
- Ensure `account_expanded` and `dictionary_attached` are present before applying `map_lines`; missing prerequisites void the operation.
- Do not reapply `map_lines` after it has been used, as it is single-use.
- If `source_rows` are missing, confirm the base worksheet contains the required source data.
- Publication is only valid when `mapped_rows` is present and the worksheet meets the deliverable criteria.