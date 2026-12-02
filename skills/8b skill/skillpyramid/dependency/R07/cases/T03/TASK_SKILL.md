# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings by first completing group expansions, account indexing, and dictionary attachment prerequisites.

## Possible Strategies
1. Load the account dictionary to establish mapping framework
2. Expand account/period/store groups to expose hierarchical data
3. Build account index linking source accounts to supplier records
4. Map source rows to reporting lines using available index and dictionary
5. Publish final mapped_rows output when all requirements are met

## Retrieved Lessons
- **Prerequisite Dependency**: Group expansions (account/period/store) and account indexing must complete before mapping (dependency-r07-r17)
- **Single-Use Constraints**: Once group expansions or indexing are applied, their outputs cannot be reused (dependency-r07-r10)
- **Dictionary Requirement**: Account dictionary must be attached before mapping can occur (dependency-r07-r06)
- **Work Unit Management**: Requires at least 5 work units for expansion/indexing + 1 for mapping + 1 for publication (dependency-r07-r16)

## Execution Checklist
1. **Load Dictionary**: Use `load_dictionary` to attach account dictionary (produces `dictionary_attached`)
2. **Expand Groups**: 
   - Execute `expand_account` (produces `account_expanded`)
   - Execute `expand_period` (produces `period_expanded`)
   - Execute `expand_store` (produces `store_expanded`)
3. **Index Accounts**: Run `index_accounts` to create `account_index`
4. **Verify Prerequisites**: 
   - Check `available_outputs` contains `dictionary_attached`, `account_expanded`, `period_expanded`, `store_expanded`, and `account_index`
   - Confirm no missing outputs from starting_stock
5. **Map Lines**: Execute `map_lines` to assign reporting lines (produces `mapped_rows`)
6. **Publish**: Use `publish` when `mapped_rows` appears in `available_outputs` and `task_success` status is active

## Cautions
- Missing any expansion/indexing output will void the candidate
- Cannot reuse group expansions or `account_index` after they're consumed
- Requires at least 5 work units (3 for expansions/indexing, 1 for mapping, 1 for publication)
- Publication must occur immediately after `mapped_rows` generation to avoid candidate voidance
- Ensure `source_rows` persists through mapping by verifying it remains in `available_outputs`

Current observations and environment feedback always override this skill.