# Account Index Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver the batch index linking source accounts to supplier record keys using the base worksheet.

## Possible Strategies
Directly invoke the `index_accounts` tool to generate the required `account_index` output since the base worksheet contains the supplier batch data.

## Retrieved Lessons
- **dependency-r04-r09**: Although it involves period expansion, the core action of using `index_accounts` aligns with the deliverable. 
- **expand-group**: While group expansion is a general strategy, it's not required here as the task can be completed directly with `index_accounts`.

## Execution Checklist
1. **Inspect** the worksheet to confirm `base_worksheet` is available and no prerequisites are missing.
2. **Apply `index_accounts`** to generate `account_index` from the base worksheet.
3. **Verify** that `account_index` is now in `available_outputs`.
4. **Publish** the worksheet once `account_index` is confirmed.

## Cautions
- Assumes `base_worksheet` contains the necessary supplier batch data without requiring additional expansions.
- Ensure no other operations (e.g., group expansions) are needed, as they would consume work units and calls.
- If `index_accounts` fails, check for missing prerequisites or incorrect data in `base_worksheet`.

Current observations and environment feedback always override this skill.