# Source Posting Register Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process a worksheet to deliver original postings (source_rows) with period, store, source account, and signed amount fields, using hierarchical data expansion and indexing workflows.

## Possible Strategies
1. Use sequential expansion of period, store, and account groups to unlock source_rows
2. Apply account indexing as prerequisite for account expansion
3. Verify work unit availability before executing resource-intensive operations

## Retrieved Lessons
- **dependency-r02-r08**: Expanding period → store → account groups in sequence is necessary to unlock source_rows
- **hierarchical-data-materialization-workflow**: Account indexing (index_accounts) must precede account expansion (expand_account)
- **dependency-r02-r13**: Account expansion requires account_index, which depends on dictionary_attached

## Execution Checklist
1. **Verify prerequisites**: 
   - Confirm `dictionary_attached` is available (from starting_stock or via `load_dictionary`)
   - Confirm `period_expanded` is already present in starting_stock

2. **Account indexing**:
   - If `account_index` is missing, execute `load_dictionary` (costs 1 work unit)
   - Follow with `index_accounts` (costs 1 work unit)

3. **Group expansion**:
   - Execute `expand_store` (costs 1 work unit)
   - Execute `expand_account` (costs 1 work unit)

4. **Final verification**:
   - Confirm `source_rows` appears in available_outputs
   - If successful, execute `publish`

5. **Resource constraints**:
   - Only 2 work units available: prioritize critical indexing operations first
   - If work units are exhausted before completing all expansions, inspect available_outputs to determine next steps

## Cautions
- Avoid redundant expansions of already-processed groups
- Verify work unit availability before executing resource-intensive operations
- Ensure `dictionary_attached` is available before attempting account indexing
- If `source_rows` remains unavailable after expansions, consider alternative mapping operations

Current observations and environment feedback always override this skill.