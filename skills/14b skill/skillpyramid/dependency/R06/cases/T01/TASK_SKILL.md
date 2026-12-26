# Account Index Handoff Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical data indexing to deliver `account_index` output linking source accounts to supplier records

## Possible Strategies
1. Expand account groups to expose source data
2. Apply account indexing to create the required batch index output
3. Verify output completeness and publish

## Retrieved Lessons
- From "Index Accounts for Account Index Delivery" (dependency-r06-r19): `index_accounts` is the only tool that produces `account_index` and must be applied after `account_expanded` is available
- From "Expand Account, Period, and Store Groups to Reveal Source Rows" (dependency-r06-r08): Sequential expansion of groups may be required to reveal prerequisite data
- From "Hierarchical Worksheet Processing Workflow": Structured approach to worksheet expansion and indexing

## Execution Checklist
1. Confirm `account_expanded` is available in `available_outputs` via `inspect`:
   - If missing, perform `expand_account` to unlock nested account data
2. Execute `index_accounts` to generate `account_index` (consumes 1 work unit)
3. Verify `account_index` appears in `available_outputs` 
4. Confirm all required deliverables are met and execute `publish`

## Cautions
- Ensure work unit budget covers both expansion and indexing operations (requires 2 work units)
- Verify that expansion operations are required based on current worksheet state (check `available_outputs` first)
- Avoid redundant processing of already-indexed accounts (check for existing `account_index` before executing `index_accounts`)

Current observations and environment feedback always override this skill.