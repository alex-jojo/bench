# Account Index Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the batch index linking source account codes to supplier record keys using the base worksheet as input.

## Possible Strategies
1. **Direct Tool Application**: Use the `index_accounts` tool to directly produce the required `account_index` output, as it is explicitly designed for this purpose.
2. **Validation Check**: Ensure the base worksheet is available and no prior operations have already generated `account_index`.
3. **Publication**: Submit the worksheet for publication once `account_index` is successfully generated.

## Retrieved Lessons
- **work-order-processing-workflow**: Sequential tool application is critical to ensure dependencies are met and outputs are validated.
- **dependency-r08-r10**: Confirm that `account_index` is the final output and that no intermediate steps (like `expand_account` or `load_dictionary`) are required for this task.
- **dependency-r08-r12**: Ensure `index_accounts` is applied only once, as reapplying it voids the candidate and ends the order.

## Execution Checklist
1. **Inspect Worksheet**: Use `inspect` to confirm the base worksheet is available and that `account_index` is not already present.
2. **Apply `index_accounts`**: Execute `index_accounts` to generate the required `account_index` output.
3. **Validate Output**: Verify that `account_index` is produced and that no single-use processing violations occurred.
4. **Publish**: Use `publish` to submit the worksheet for the deliverable once all prerequisites are met.

## Cautions
- **Single-Use Processing**: Applying `index_accounts` more than once voids the candidate and ends the order. Ensure this tool is used only once.
- **Prerequisite Check**: Confirm that the base worksheet is available and that no conflicting outputs (e.g., `dictionary_attached`) are present.
- **Environment Feedback**: Current observations and environment feedback always override this skill. If `account_index` is already present, skip processing.

Current observations and environment feedback always override this skill.