# Build Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the batch index linking source account codes to supplier record keys using the `index_accounts` tool, ensuring the required output `account_index` is produced and published.

## Possible Strategies
1. **Expand Period Group**: Use `expand_period` to materialize the `period_expanded` output, which is a prerequisite for `index_accounts`.
2. **Apply Index Accounts**: Use `index_accounts` to directly produce the `account_index` output.
3. **Publish**: Submit the worksheet for delivery once `account_index` is confirmed.

## Retrieved Lessons
- **`index_accounts`**: Directly produces `account_index` when applied with the base worksheet and period expansion.
- **`expand_period`**: Required to enable `index_accounts` in this trajectory.
- **`publish`**: Accepts the worksheet when `account_index` is present.

## Execution Checklist
1. **Expand Period Group**: Call `expand_period` to generate `period_expanded` (required for `index_accounts`).
2. **Apply Index Accounts**: Call `index_accounts` to generate `account_index` (direct output).
3. **Verify Output**: Confirm `account_index` is present in available outputs.
4. **Publish**: Call `publish` to submit the worksheet for delivery.

## Cautions
- **Single-Use Operations**: Reapplying `index_accounts` after it has been used voids the candidate.
- **Prerequisite Checks**: Ensure `period_expanded` is present before calling `index_accounts`.
- **Work Unit Constraints**: Use exactly 2 work units (1 for `expand_period`, 1 for `index_accounts`).
- **Environment Feedback**: Current observations override this skill; adapt steps if `period_expanded` is already present.

Current observations and environment feedback always override this skill.