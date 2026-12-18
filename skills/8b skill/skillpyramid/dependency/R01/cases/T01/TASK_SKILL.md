# Account Index Generation via Group Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` output by expanding the account group and building the batch index from the base worksheet.

## Possible Strategies
1. Confirm `account_expanded` is missing via `inspect`
2. Expand account group using `expand_account` to generate `account_expanded`
3. Use `index_accounts` to create `account_index` from `account_expanded`
4. Validate `account_index` availability via `inspect`
5. Publish when `account_index` is confirmed

## Retrieved Lessons
- **Account Expansion Requirement**: `expand_account` is mandatory before `index_accounts` (dependency-r01-r18)
- **Single Path to Index**: `index_accounts` is the only valid tool for creating `account_index` (dependency-r01-r14)
- **Prerequisite Validation**: Always verify `account_expanded` availability before indexing (dependency-r01-r09)

## Execution Checklist
- [ ] Inspect available outputs to confirm `account_expanded` is missing
- [ ] Execute `expand_account` to generate `account_expanded`
- [ ] Inspect again to verify `account_expanded` appears in `available_outputs`
- [ ] Apply `index_accounts` to create `account_index` from `account_expanded`
- [ ] Final inspect to confirm `account_index` is available
- [ ] Publish when `account_index` meets delivery requirements

## Cautions
- **Work Unit Limit**: Only 2 work units available - avoid unnecessary operations
- **Single Expansion**: Reapplying `expand_account` on existing `account_expanded` voids the candidate
- **Index Only Path**: No alternate routes to create `account_index` - `index_accounts` is required
- **Prerequisite Order**: Must expand account group before indexing

Current observations and environment feedback always override this skill.