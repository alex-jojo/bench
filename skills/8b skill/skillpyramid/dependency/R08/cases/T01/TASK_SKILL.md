# Generate Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` deliverable by directly applying the `index_accounts` tool to the base worksheet, which contains the supplier's batch data.

## Possible Strategies
1. Verify `account_index` is not already available in `available_outputs`
2. Execute `index_accounts` to produce the required output
3. Publish the completed worksheet once the index is generated

## Retrieved Lessons
- **expand-group-to-materialize-key**: While group expansion is a general pattern, this task requires a direct index generation rather than group expansion.
- **dependency-r08-r09**: Store expansion workflows are not needed here since the deliverable is the index itself, not mapped rows or aggregated totals.

## Execution Checklist
- **Check availability**: Confirm `account_index` is not already in `available_outputs` via `inspect`
- **Execute index_accounts**: Apply the `index_accounts` tool to the base worksheet (no additional parameters needed)
- **Verify output**: Ensure `account_index` appears in `available_outputs` after execution
- **Publish**: Submit the worksheet using `publish` when the index is confirmed available

## Cautions
- **Prerequisite awareness**: While the base worksheet contains the supplier's batch, ensure it includes the necessary source data for indexing
- **Single-use constraint**: Applying `index_accounts` again would void the candidate
- **Resource limits**: Monitor remaining calls (4) and work units (2) to avoid exceeding limits during execution

Current observations and environment feedback always override this skill.