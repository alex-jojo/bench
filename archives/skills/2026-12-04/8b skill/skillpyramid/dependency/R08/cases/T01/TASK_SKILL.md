# Account Index Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver the account index linking source accounts to supplier record keys by expanding the account group and applying the index_accounts tool.

## Possible Strategies
1. Expand the account group to unlock source accounts for indexing.
2. Use the index_accounts tool to generate the required account_index output.
3. Verify the output exists before publishing.

## Retrieved Lessons
- **Expand Account Group First**: Use `expand_account` to create `account_expanded` (dependency-r08-r02, dependency-r08-r11).
- **Direct Indexing**: Apply `index_accounts` directly to produce `account_index` (task_instruction).
- **Outermost Group Requirement**: Ensure `account` is the outermost group to avoid voiding the candidate (expand-group).

## Execution Checklist
1. **Inspect Worksheet**: Confirm `account_expanded` is missing from `available_outputs` using `inspect`.
2. **Expand Account Group**: Apply `expand_account` to generate `account_expanded`.
3. **Verify Expansion**: Check `account_expanded` appears in `available_outputs`.
4. **Index Accounts**: Use `index_accounts` to create `account_index` from `source_rows` (unlocked by `account_expanded`).
5. **Publish Deliverable**: Submit the worksheet via `publish` once `account_index` is confirmed.

## Cautions
- **Outermost Group**: Expanding non-outermost groups voids the candidate; verify `account` is outermost.
- **Prerequisite Check**: Assumes `account_expanded` is missing; if present, skip expansion.
- **Resource Limits**: 2 work units and 4 calls available—expand and index use 2 calls, leaving 2 for verification/publishing.
- **No Redundancy**: This skill does not handle dictionary loading or aggregation; focus on expansion and indexing.

Current observations and environment feedback always override this skill.