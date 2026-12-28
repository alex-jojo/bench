# Account Index Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a batch index linking source account codes to their supplier record keys using the base worksheet's preloaded supplier data.

## Possible Strategies
1. Directly apply `index_accounts` to produce the required `account_index` output, as the base worksheet already contains the supplier's batch data.
2. Verify that no group expansions (e.g., `expand_account`) are needed since the supplier data is preloaded.
3. Use `publish` once `account_index` is generated to submit the worksheet for delivery.

## Retrieved Lessons
- **group-hierarchy-initialization**: Group expansions are typically prerequisites, but preloaded supplier data eliminates the need for `expand_account`.
- **dependency-r02-r03**: The sequence `expand_period`, `expand_store`, `expand_account` is valid, but skipping expansions is permissible when supplier data is already present.
- **dependency-r02-r05**: `index_accounts` requires `account_index` as output, which is directly achievable here.

## Execution Checklist
1. **Check Prerequisites**: Confirm the base worksheet contains supplier data (already satisfied per task context).
2. **Apply `index_accounts`**: Execute the tool to generate `account_index`.
3. **Validate Output**: Use `inspect` to verify `account_index` is produced.
4. **Publish**: Submit the worksheet via `publish` when `account_index` is confirmed.

## Cautions
- Avoid reapplying `index_accounts` after it has been used, as it is single-use.
- Ensure no missing prerequisites (e.g., `dictionary_attached`) interfere with `index_accounts`.
- If `account_index` is not generated, recheck the base worksheet's supplier data availability.