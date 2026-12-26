# Account Index Handoff Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-indexing-and-handoff task to deliver the `account_index` output linking source accounts to supplier record keys.

## Possible Strategies
1. Directly use `index_accounts` if `account_expanded` is already available in starting_stock.
2. If `account_expanded` is missing, first expand the account group using `expand_account` to materialize the required key.
3. Confirm `account_index` matches the required_output before publishing.

## Retrieved Lessons
- **group-expansion-for-key-materialization**: Use `expand_account` to materialize `account_expanded` when it is missing from available outputs.
- **dependency-r09-r09**: `expand_account` is required to generate `source_rows` before `index_accounts` can be applied.
- **dependency-r09-r05**: Resource constraints require careful sequencing to avoid voiding candidates or exceeding call limits.

## Execution Checklist
1. **Verify prerequisites**: Use `inspect` to check if `account_expanded` is present in available_outputs.
2. **Expand account group**: If `account_expanded` is missing, apply `expand_account` to generate it (consumes 1 work unit and 1 call).
3. **Generate index**: Apply `index_accounts` to produce `account_index` (consumes 1 work unit and 1 call).
4. **Confirm output**: Verify `account_index` is present in available_outputs and matches the required_output.
5. **Publish**: Use `publish` to submit the worksheet (costs 0 work units and 1 call).

## Cautions
- Do not apply `index_accounts` without first ensuring `account_expanded` is available (will void the candidate).
- Monitor remaining_calls (max 4) and work_units (max 2) to avoid exceeding limits.
- Avoid redundant expansions of account groups that are already in starting_stock.
- Dictionary attachment (`load_dictionary`) is not required for this specific deliverable unless explicitly mandated.

Current observations and environment feedback always override this skill.