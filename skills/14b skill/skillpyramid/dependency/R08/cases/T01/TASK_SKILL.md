# Account Index Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a data-indexing deliverable by producing the `account_index` output that links source account codes to supplier record keys.

## Possible Strategies
1. Expand the account group to materialize source accounts (if not already available)
2. Directly generate the account index using the `index_accounts` tool
3. Confirm the generated `account_index` matches the required output
4. Finalize by publishing when deliverable is complete

## Retrieved Lessons
- From *dependency-r08-r02*: Expanding the account group (`expand_account`) is required to materialize source accounts before indexing operations can proceed.
- From *data-preparation-workflow*: Prerequisite operations (like account expansion) must be completed before executing core processing tools.
- From *dependency-r08-r10*: Sequential expansion of groups (account first, then store) ensures prerequisite data is available for downstream operations.

## Execution Checklist
1. **Check for account_expanded**  
   Use `inspect` to verify if `account_expanded` is already available in `available_outputs`. If missing, execute `expand_account` to materialize source accounts.

2. **Generate account_index**  
   Run `index_accounts` to produce the required `account_index` output. This operation consumes 1 work unit.

3. **Verify deliverable completeness**  
   Confirm `account_index` is present in `available_outputs` and matches the work order's `required_output` field.

4. **Publish the worksheet**  
   Execute `publish` to submit the completed worksheet. This action consumes 1 call but no work units.

## Cautions
- Do not skip `expand_account` if `account_expanded` is missing, as this will void the candidate when calling `index_accounts`.
- Publishing requires exact output name matching (`account_index`). Verify this matches the work order's `required_output` before finalizing.
- Avoid redundant expansions or operations that consume work units without contributing to the deliverable.

Current observations and environment feedback always override this skill.