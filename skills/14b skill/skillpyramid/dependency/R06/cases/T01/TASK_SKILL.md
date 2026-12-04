# Account Index Handoff Optimizer

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the required `account_index` output by managing prerequisites and avoiding redundant operations in worksheet processing.

## Possible Strategies
1. Directly execute `index_accounts` if `dictionary_attached` is already present
2. First attach the dictionary via `load_dictionary` if `dictionary_attached` is missing
3. Verify deliverable completeness before publishing

## Retrieved Lessons
- From **data-preparation-output-workflow**: Prerequisite management is critical for worksheet processing chains
- From **dependency-r06-r04**: `index_accounts` is sufficient for `account_index` when `dictionary_attached` is present
- From **dependency-r06-r07**: Processing steps must follow dependency order to avoid voiding operations

## Execution Checklist
1. **Verify base_worksheet** is present in starting_stock
2. **Check for dictionary_attached** using `inspect`:
   - If missing, execute `load_dictionary` (consumes 1 work unit)
3. **Execute index_accounts** (consumes 1 work unit) to produce `account_index`
4. **Validate deliverable**:
   - Confirm `account_index` appears in available_outputs
   - Ensure no conflicting operations were applied
5. **Publish** when deliverable is complete (costs 0 work units)

## Cautions
- Avoid executing `index_accounts` without `dictionary_attached` (will void the order)
- Confirm work units ≥ 2 before starting (1 for dictionary load, 1 for indexing)
- Do not re-run `index_accounts` after successful execution (single-use operation)
- Verify no prior expansions (like `expand_account`) conflict with index generation

Current observations and environment feedback always override this skill.