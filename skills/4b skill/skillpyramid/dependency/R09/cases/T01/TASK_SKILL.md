# Account Index Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a batch index linking source account codes to supplier record keys using the base worksheet and available tools.

## Possible Strategies
1. Directly apply `index_accounts` to produce the required `account_index` output.
2. Verify the base worksheet is available and unmodified before processing.
3. Publish immediately after generating `account_index` as it meets the deliverable criteria.

## Retrieved Lessons
- **dependency-r09-r06**: Batch indexing can be achieved by directly applying `index_accounts` when the base worksheet is available.
- **dependency-r09-r18**: `account_expanded` is not required for this task; focus on `account_index` production.
- **dependency-r09-r08**: Ensure the base worksheet remains untouched until indexing is complete.

## Execution Checklist
1. **Confirm base_worksheet is available** (already present per task setup).
2. **Apply `index_accounts`** to generate `account_index` (required output).
3. **Verify `account_index` is produced** (no prior operations have created it).
4. **Publish** when `account_index` is present, as it satisfies the deliverable.

## Cautions
- Avoid reapplying `index_accounts` if already performed (permits voiding the candidate).
- Ensure the base worksheet is not modified before indexing to prevent data corruption.
- Do not use expansion tools (`expand_account`, `expand_period`, etc.) unless explicitly required by the task (not applicable here).
- Publication is only valid when `account_index` is present and no prior operations have failed.