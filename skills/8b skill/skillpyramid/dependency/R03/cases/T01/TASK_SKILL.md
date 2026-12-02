# Generate Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` output by directly applying the `index_accounts` tool to the base worksheet, fulfilling the requirement to link source accounts to supplier record keys.

## Possible Strategies
1. Verify the base worksheet contains the supplier's batch (already provided in starting_stock).
2. Apply the `index_accounts` tool to build the batch index directly, as no intermediate expansion (e.g., `account_expanded`) is required for this deliverable.
3. Confirm `account_index` is available in `available_outputs` after execution.
4. Publish the worksheet once `account_index` is confirmed.

## Retrieved Lessons
- **Avoid redundant expansions**: The `expand_account` tool is not required here, as `index_accounts` can be applied directly to the base worksheet (no mention of needing `account_expanded` for this task).
- **Prerequisite validation**: Ensure `account_index` is not already present before invoking `index_accounts` to prevent overwriting or voiding the candidate.
- **Publication dependency**: Use `publish` only after confirming `account_index` is available in `available_outputs`.

## Execution Checklist
- **Check base worksheet**: Confirm `base_worksheet` is present in `starting_stock` (already satisfied).
- **Apply index_accounts**: Execute the `index_accounts` tool to generate `account_index`.
- **Verify output**: Use `inspect` to confirm `account_index` is in `available_outputs`.
- **Publish**: Submit the worksheet via `publish` once `account_index` is validated.

## Cautions
- **No redundant steps**: Avoid using `expand_account` or `map_lines` unless explicitly required (this task only needs `account_index`).
- **Work unit limits**: Monitor remaining calls and work units to ensure the workflow completes within constraints.
- **Prerequisite absence**: If `account_index` already exists, skip processing to prevent voiding the candidate.

Current observations and environment feedback always override this skill.