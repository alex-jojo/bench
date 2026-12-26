# Source Posting Register Creation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate worksheet-processing outputs containing source_rows with period, store, source account, and signed amount fields.

## Possible Strategies
1. Expand period, account, and store groups sequentially to unlock source_rows
2. Verify required fields (period, store, source account, signed amount) are present
3. Publish when source_rows meets deliverable criteria

## Retrieved Lessons
- From dependency-r07-r08: Expanding period, account, and store groups in sequence generates source_rows
- From dependency-r07-r10: Account and store expansion must precede mapping operations
- From dependency-r07-r06: Dictionary loading and indexing are prerequisites for mapping operations

## Execution Checklist
1. Check available_outputs for existing period_expanded, account_expanded, store_expanded
2. If missing, execute:
   - expand_period (consumes 1 work unit)
   - expand_account (consumes 1 work unit)
   - expand_store (consumes 1 work unit)
3. Verify source_rows appears in available_outputs
4. Confirm all required fields (period, store, source account, signed amount) are present in source_rows
5. Execute publish (0 work units)

## Cautions
- Avoid redundant expansions that consume calls without value
- Verify work unit availability before expanding groups
- Ensure all required fields are present in final source_rows output
- Do not attempt mapping operations unless deliverable requires mapped_rows

Current observations and environment feedback always override this skill.