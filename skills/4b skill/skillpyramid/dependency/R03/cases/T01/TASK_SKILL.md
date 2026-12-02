# Account Index Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a batch index linking source account codes to supplier record keys using the base worksheet as input.

## Possible Strategies
Apply the `index_accounts` tool directly to the base worksheet to produce the required `account_index` output. This approach leverages the tool's explicit purpose and avoids unnecessary expansions or mappings.

## Retrieved Lessons
- `index_accounts` is explicitly designed to build the required batch index.
- Sequential tool application (as in workflow-driven-worksheet-preparation) is unnecessary here since `index_accounts` is a direct solution.

## Execution Checklist
1. **Check Prerequisites**: Ensure the base worksheet is available and no prior `index_accounts` operation has been applied.
2. **Apply Tool**: Use `index_accounts` to generate `account_index` from the base worksheet.
3. **Verify Output**: Confirm `account_index` is present in the worksheet.
4. **Publish**: Submit the worksheet for delivery once `account_index` is successfully generated.

## Cautions
- Avoid reapplying `index_accounts` if it has already been used, as this voids the candidate.
- Ensure no missing prerequisites (e.g., `dictionary_attached`) interfere with the operation, though `index_accounts` does not depend on external dictionaries.
- Single-use processing applies only to tools already performed; `index_accounts` is applied once and completes the task.

Current observations and environment feedback always override this skill.