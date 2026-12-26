# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `mapped_rows` output by expanding account groups, building account indexes, and mapping original postings to reporting lines for financial reporting deliverables.

## Possible Strategies
1. Expand the account group to unlock indexing capabilities
2. Build an account index linking source accounts to supplier records
3. Map original postings to reporting lines using the account index
4. Publish the final mapped_rows output when all requirements are met

## Retrieved Lessons
- **dependency-r03-r17**: Use `expand_account` → `index_accounts` → `map_lines` sequence for mapping workflow
- **expand-account**: Account expansion is a prerequisite for indexing and mapping operations
- **dependency-r03-r06**: Mapping requires account expansion and mapping tools in sequence

## Execution Checklist
1. **Verify prerequisites**: Confirm `base_worksheet` and `store_expanded` are available in `available_outputs`  
2. **Expand account group**: Apply `expand_account` to generate `account_expanded` (required for indexing)  
3. **Build account index**: Apply `index_accounts` to create `account_index` linking source accounts to supplier records  
4. **Map lines**: Apply `map_lines` to assign reporting lines to original postings, producing `mapped_rows`  
5. **Publish output**: Use `publish` to submit `mapped_rows` when it appears in `available_outputs`  

## Cautions
- Ensure `account_expanded` is not already present before invoking this skill  
- Verify `base_worksheet` contains source data before mapping  
- Single-use operations: Reapplying any step voids the candidate  
- Confirm `mapped_rows` appears in `available_outputs` before publishing  

Current observations and environment feedback always override this skill.