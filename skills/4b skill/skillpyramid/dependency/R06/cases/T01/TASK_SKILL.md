# Generate Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Create a batch index linking each source account code to its supplier record key using the `index_accounts` tool.

## Possible Strategies
1. Apply the `index_accounts` tool to generate the required `account_index` output.
2. Verify the presence of `account_index` in available outputs.
3. Publish the worksheet once the required output is produced.

## Retrieved Lessons
- The `index_accounts` tool directly produces the required `account_index` output, fulfilling the work order's target.
- No additional expansions (e.g., `expand_account`, `expand_period`, `expand_store`) are needed in this specific case.
- Publication is valid once `account_index` is produced, regardless of other outputs.

## Execution Checklist
1. **Apply `index_accounts`**: Use the `index_accounts` tool to generate the `account_index` output.
2. **Verify `account_index`**: Confirm that `account_index` is present in the available outputs.
3. **Publish**: Submit the worksheet for delivery using the `publish` tool once the required output is produced.

## Cautions
- **Single-use processing**: The `index_accounts` tool can only be applied once. Reapplying it after use is invalid and voids the candidate.
- **Prerequisite check**: Ensure the `base_worksheet` contains the necessary data for the `index_accounts` tool to function correctly.
- **No conflicting operations**: After applying `index_accounts`, no other operations (e.g., `expand_account`, `aggregate`) should be performed, as they may invalidate the output.

Current observations and environment feedback always override this skill.