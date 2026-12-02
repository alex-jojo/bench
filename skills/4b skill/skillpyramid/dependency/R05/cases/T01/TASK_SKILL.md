# Build Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a batch index linking source account codes to supplier record keys using the `index_accounts` tool, then publish the worksheet when the deliverable is complete.

## Possible Strategies
1. Apply `index_accounts` to directly produce the required output `account_index`.
2. Verify the presence of `account_index` in `available_outputs`.
3. Publish the worksheet once the deliverable is met.

## Retrieved Lessons
- **index_accounts**: Directly generates `account_index` as the required output.
- **group-expansion-and-publication-pattern**: Ensures processing and publication sequence, though group expansion is not required here.

## Execution Checklist
1. **Apply `index_accounts`**: Use the tool to generate `account_index` from the base worksheet.
2. **Verify Output**: Confirm `account_index` is present in `available_outputs` before proceeding.
3. **Publish**: Submit the worksheet for publication once `account_index` is materialized.

## Cautions
- **Single-use Processing**: `index_accounts` can only be applied once. Reapplying voids the order.
- **Prerequisite Check**: Ensure `base_worksheet` is available and no missing prerequisites exist before executing.
- **Publication Condition**: Only publish when `account_index` is present and the worksheet meets the deliverable criteria.

Current observations and environment feedback always override this skill.