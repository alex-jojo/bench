# Generate Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Create the batch index linking each source account code to its supplier record key using the worksheet's base data and available tools.

## Possible Strategies
1. Directly apply the `index_accounts` tool to generate the required `account_index` output from the base worksheet.
2. Verify that no prior `account_index` exists to avoid irreversible voiding of the candidate.
3. Use the `publish` tool once the `account_index` is successfully generated and the worksheet meets delivery criteria.

## Retrieved Lessons
- The `index_accounts` tool directly produces the required `account_index` output (dependency-r07-r02).
- The base worksheet contains the necessary starting data (starting_stock: base_worksheet).
- Publication is valid only after `account_index` is available (common_instructions).

## Execution Checklist
1. **Check for existing `account_index`:** Use `inspect` to confirm `account_index` is not already present.
2. **Apply `index_accounts`:** Execute the `index_accounts` tool to build the batch index.
3. **Verify output:** Use `inspect` to confirm `account_index` is produced and the worksheet meets deliverable criteria.
4. **Publish:** Use the `publish` tool to submit the worksheet for delivery once the output is validated.

## Cautions
- **Prevent candidate voiding:** Do not apply `index_accounts` if `account_index` already exists.
- **Work unit constraints:** Ensure sufficient work units (2 available) are reserved for this step.
- **Order dependency:** `index_accounts` must be applied before `publish` to ensure the output is valid.
- **Environment feedback:** Current observations indicate `account_index` is initially missing, so direct application is safe.