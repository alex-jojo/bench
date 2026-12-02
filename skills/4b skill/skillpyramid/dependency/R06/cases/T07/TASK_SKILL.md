# Assign Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using the `map_lines` tool, ensuring the required output `mapped_rows` is generated and published.

## Possible Strategies
1. **Attach the account dictionary** using `load_dictionary` to provide necessary data for mapping.
2. **Build the account index** with `index_accounts` to link source accounts to supplier records.
3. **Assign reporting lines** using `map_lines` to generate `mapped_rows`.
4. **Publish** the worksheet once `mapped_rows` is produced.

## Retrieved Lessons
- **load_dictionary**: Attaches the account dictionary, essential for `index_accounts`.
- **index_accounts**: Builds the account index required for `map_lines`.
- **map_lines**: Assigns reporting lines to source accounts, producing `mapped_rows`.
- **publish**: Submits the worksheet for delivery when `mapped_rows` is present.

## Execution Checklist
1. **Check available outputs**: Ensure `base_worksheet` and `account_expanded` are present (already in starting stock).
2. **Apply `load_dictionary`**: Attach the account dictionary to enable `index_accounts`.
3. **Apply `index_accounts`**: Generate `account_index` to link source accounts to supplier records.
4. **Apply `map_lines`**: Assign reporting lines to source accounts, producing `mapped_rows`.
5. **Validate `mapped_rows`**: Confirm it is present in `available_outputs`.
6. **Publish**: Submit the worksheet using `publish` to deliver the result.

## Cautions
- **Ensure prerequisites**: `load_dictionary` and `index_accounts` must be applied before `map_lines`.
- **Avoid reapplying tools**: Once `map_lines` is used, do not reapply it as it is single-use.
- **Preserve `source_rows`**: If `source_rows` is required, ensure it is not overwritten by `map_lines`.
- **Check work units**: Ensure sufficient work units are available for each step.