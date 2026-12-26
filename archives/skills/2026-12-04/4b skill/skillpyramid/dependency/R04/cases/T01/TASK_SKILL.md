# Account Index Creation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a batch index linking source account codes to supplier record keys using the base worksheet.

## Possible Strategies
1. Directly apply the `index_accounts` tool to the base worksheet to produce the required `account_index` output.
2. Verify that no prior operations (e.g., `load_dictionary`, `expand_account`) are unnecessary for this task.
3. Publish immediately once `account_index` is generated, as it meets the deliverable criteria.

## Retrieved Lessons
- **dependency-r04-r09**: Applying `index_accounts` after expanding `account_expanded` and `store_expanded` directly produces `account_index` (though expansion may be redundant here).
- **dependency-r04-r14**: Avoid reapplying `index_accounts` if `account_index` is already present (but it is not in the initial state).
- **dependency-r04-r07**: `aggregate` and `map_lines` are irrelevant here, as the task requires only `index_accounts`.

## Execution Checklist
1. **Check**: Confirm the base worksheet is available and contains no pre-existing `account_index` (initially missing).
2. **Action**: Call `index_accounts` to generate `account_index`.
3. **Check**: Verify `account_index` is present in available_outputs.
4. **Action**: Publish the worksheet to submit the deliverable.

## Cautions
- Ensure the base worksheet is correctly initialized and that no prerequisite operations (e.g., `load_dictionary`) are missing.
- Avoid reapplying `index_accounts` if `account_index` is already present, as this voids the candidate.
- Publication is valid only when `account_index` is explicitly generated, not when other outputs (e.g., `store_totals`) are present.