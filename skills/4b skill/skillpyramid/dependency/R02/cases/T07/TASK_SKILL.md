# Map Source to Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account using the worksheet's processing tools, leveraging pre-expanded period and store groups from the starting stock.

## Possible Strategies
1. **Expand Account Group**: Use `expand_account` to generate `account_expanded` if missing.
2. **Index Accounts**: Apply `index_accounts` to create `account_index` for mapping.
3. **Map Lines**: Use `map_lines` to assign reporting lines once prerequisites are met.
4. **Publish**: Submit the worksheet for delivery once `mapped_rows` is generated.

## Retrieved Lessons
- **`expand_account`**: Required to generate `account_expanded` for `map_lines`.
- **`index_accounts`**: Necessary to build `account_index` for mapping.
- **`map_lines`**: Produces `mapped_rows` after `account_expanded` and `account_index`.

## Execution Checklist
1. **Check for `account_expanded`**: If missing, apply `expand_account`.
2. **Verify `account_index`**: Ensure `index_accounts` has been applied.
3. **Apply `map_lines`**: Assign reporting lines to source accounts.
4. **Publish**: Submit the worksheet when `mapped_rows` is available.

## Cautions
- Missing `account_expanded` or `account_index` will prevent `map_lines` from executing.
- Limited work units require prioritizing essential operations (e.g., expand account first).
- Pre-expanded `period_expanded` and `store_expanded` from starting stock may reduce the need for additional expansions.
- Always inspect the worksheet to confirm outputs before publishing.