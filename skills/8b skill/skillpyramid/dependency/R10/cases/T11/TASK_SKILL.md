# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source_rows by expanding period and account groups, then publish the worksheet once the deliverable is complete.

## Possible Strategies
1. Expand the period group to unlock period-level data.
2. Expand the account group to unlock source account details.
3. Verify source_rows are available in available_outputs.
4. Publish the worksheet to finalize the deliverable.

## Retrieved Lessons
- **Expand period and account groups**: Sequential expansion of period and account groups is necessary to unlock source_rows (from dependency-r10-r20).
- **Single-group expansion**: Use `expand_period` and `expand_account` directly as they produce `period_expanded` and `account_expanded` (from expand-group).
- **Publish when complete**: Publication finalizes the order once source_rows are available (from dependency-r10-r08).

## Execution Checklist
1. **Check starting stock**: Confirm `store_expanded` is available (already in starting_stock).
2. **Expand period group**: Use `expand_period` to generate `period_expanded`.
3. **Expand account group**: Use `expand_account` to generate `account_expanded`.
4. **Verify source_rows**: Confirm `source_rows` appears in `available_outputs` after expansions.
5. **Publish worksheet**: Use `publish` to submit the deliverable when all requirements are met.

## Cautions
- **Work unit limits**: Expanding groups consumes 1 work unit each; ensure sufficient units before starting.
- **Prerequisite outputs**: Expanding groups requires the group to be the outermost remaining group.
- **No redundant steps**: Avoid expanding store again since `store_expanded` is already in starting_stock.
- **Finalize with publish**: Publication ends the order, so ensure all outputs are ready before calling `publish`.

Current observations and environment feedback always override this skill.