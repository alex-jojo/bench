# Generate Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a batch index mapping source account codes to supplier record keys using the base worksheet and required tools.

## Possible Strategies
1. Directly apply `index_accounts` to generate the `account_index` output, as it is explicitly designed for this task.
2. Verify that no prior expansions (e.g., `expand_account`, `expand_store`) have been performed, as they could conflict with the index construction.
3. Confirm the base worksheet contains the supplier's batch before initiating processing.

## Retrieved Lessons
- **dependency-r08-r09**: Confirm that `index_accounts` produces `account_index` when `store_expanded` is available. While store expansion is not strictly required here, it ensures compatibility with the supplier's batch structure.
- **hierarchical-grouping-and-processing-for-publication**: Follow the principle of using direct tools (e.g., `index_accounts`) when they align with the task's deliverable.

## Execution Checklist
1. **Check Prerequisites**: Ensure the base worksheet contains the supplier's batch and no conflicting expansions (e.g., `account_expanded`) have been applied.
2. **Apply Tool**: Use `index_accounts` to generate the `account_index` output.
3. **Validate Output**: Confirm `account_index` is produced and meets the task's requirements.
4. **Publish**: Submit the worksheet for publication once `account_index` is validated.

## Cautions
- Avoid reapplying `index_accounts` after it has been used, as it voids the candidate.
- Ensure `source_rows` or `store_expanded` are available if the supplier's batch requires them for accurate mapping.
- Publication is only valid if `account_index` is explicitly confirmed as complete, even if other outputs (e.g., `store_totals`) are generated.

Current observations and environment feedback always override this skill.