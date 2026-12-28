# Build Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Create a batch index linking source account codes to supplier record keys using the base worksheet and the index_accounts tool.

## Possible Strategies
Use the `index_accounts` tool directly to generate the required `account_index` output from the base worksheet. No additional expansions or mappings are necessary for this task.

## Retrieved Lessons
- `index_accounts` is the direct tool for producing `account_index`.
- The `publish` tool is valid when `account_index` is present.
- Single-use processing prevents reapplying `index_accounts` after it has been used.

## Execution Checklist
1. **Call `index_accounts`**: Apply the tool to generate `account_index` from the base worksheet.
2. **Verify `account_index` is present**: Confirm the output is available after the tool is used.
3. **Publish**: Submit the worksheet for delivery once `account_index` is confirmed.

## Cautions
- Processing is single-use; reapplying `index_accounts` after it's been used invalidates the result.
- Ensure no prerequisite operations are missing before calling `index_accounts`.
- Do not include unnecessary steps like expanding accounts or periods, as they are not required for this task.