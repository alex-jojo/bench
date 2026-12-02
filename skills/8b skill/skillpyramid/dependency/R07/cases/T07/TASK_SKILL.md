# Reporting-Line Assignment with Group Expansion and Indexing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using expanded group data and an account index, ensuring all prerequisites are completed before mapping.

## Possible Strategies
1. Confirm prerequisite outputs (`period_expanded`, `account_expanded`, `store_expanded`, `account_index`) are available via `inspect`
2. Execute `map_lines` to assign reporting lines using `store_expanded` and `account_index`
3. Validate `mapped_rows` generation before `publish`

## Retrieved Lessons
- **Group Expansion Prerequisites**: Must complete `expand_period`, `expand_account`, `expand_store`, and `index_accounts` before mapping (from `group-expansion-indexing-prerequisites`)
- **Account Index Dependency**: Requires `account_index` to be present before `map_lines` (from `dependency-r07-r16`)
- **Mapping Sequence**: Map source rows to reporting lines only after all group expansions and indexing are complete (from `dependency-r07-r17`)

## Execution Checklist
1. **Verify Prerequisites**:  
   - Check `available_outputs` contains `period_expanded`, `account_expanded`, `store_expanded`, and `account_index` via `inspect`  
   - Confirm `dictionary_attached` is present (required for account mapping)

2. **Execute Mapping**:  
   - Run `map_lines` to assign reporting lines using `store_expanded` and `account_index`  
   - Validate `mapped_rows` appears in `available_outputs` after mapping

3. **Finalize Delivery**:  
   - Use `publish` to submit `mapped_rows` when worksheet meets deliverable requirements  
   - Ensure remaining work units (minimum 2) cover `map_lines` and `publish` operations

## Cautions
- Missing any prerequisite output (e.g., unexpanded groups) voids the candidate  
- Cannot reuse expanded groups or `account_index` after they are consumed  
- Insufficient work units (<3) will prevent successful `map_lines` or `publish`  
- Delaying `publish` after `mapped_rows` generation invalidates the deliverable  

Current observations and environment feedback always override this skill.