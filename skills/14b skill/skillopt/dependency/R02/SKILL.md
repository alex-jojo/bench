

## Prerequisite Validation
Before executing operations:
1. Use `inspect` to check `available_outputs` for required prerequisites
2. Skip operations already performed by supplier
3. Avoid operations with missing dependencies (e.g., `expand_account` requires `account_index`)
4. Confirm required inputs (e.g., `dictionary_attached`, `source_rows`) are present

## Operation Sequencing Rules
Follow dependency order:
1. Complete prerequisites first (e.g., `load_dictionary` before `index_accounts`)
2. Avoid redundant operations (e.g., skip `load_dictionary` if `dictionary_attached` exists)
3. Only publish when `available_outputs` contains the requested deliverable
4. Use `inspect` to confirm progress toward target output

## Output Dependency Mapping
Always map required deliverables to their generating operations:
- `account_expanded` → `expand_account`
- `source_rows` → `expand_store`/`expand_period`
- `account_index` → `index_accounts`
- `store_totals` → `aggregate`
Verify this matches tool definitions' `produces` fields.

## Error Recovery Protocol
If an operation fails:
- Check `observation.episode_completed_operations` for completed steps
- Use `inspect` to diagnose missing prerequisites
- Reattempt only operations that are both required and feasible given current `available_outputs`
- Avoid irreversible failures by validating operations before execution
