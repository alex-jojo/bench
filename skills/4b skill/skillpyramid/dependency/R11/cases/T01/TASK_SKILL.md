# Build Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Create a batch index linking source account codes to supplier record keys using the `index_accounts` tool, ensuring minimal processing and valid workflow.

## Possible Strategies
1. Apply the `index_accounts` tool to generate the required `account_index` output from the base worksheet.
2. Validate that `account_index` is produced and meets the deliverable criteria.
3. Publish the worksheet once the required output is confirmed.

## Retrieved Lessons
- **`index_accounts`**: Directly produces `account_index`, which is the target deliverable.
- **Group expansion and publication**: Workflow structure for validation and publication when the required output is generated.

## Execution Checklist
1. **Apply `index_accounts`**: Use the `index_accounts` tool to build the batch index linking source accounts to supplier record keys. This operation generates the `account_index` output.
2. **Validate `account_index`**: Confirm that `account_index` is present in the worksheet after the tool is applied. This ensures the deliverable is met.
3. **Publish**: Submit the worksheet for the requested delivery using the `publish` tool. Publication is valid when `account_index` is present and no conflicting operations have invalidated the worksheet.

## Cautions
- **Single-use rule**: Applying `index_accounts` after it has already been used voids the candidate. Ensure this tool is applied only once.
- **Supplier batch context**: The base worksheet (`base_worksheet`) is already available, so no additional steps are needed beyond applying `index_accounts`.
- **Publication validity**: Only publish when `account_index` is confirmed and the worksheet meets the deliverable criteria. Avoid reapplying tools that could invalidate the candidate.

Current observations and environment feedback always override this skill.