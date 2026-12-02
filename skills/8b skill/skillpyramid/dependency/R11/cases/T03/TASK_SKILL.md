# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings by expanding necessary groups, indexing accounts, and generating `mapped_rows` as the deliverable.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary to enable account indexing.
2. **Expand Period Group**: Use `expand_period` to unlock period metadata required for mapping.
3. **Index Accounts**: Link source accounts to supplier keys using the dictionary.
4. **Map Lines**: Assign reporting lines to original postings, generating `mapped_rows`.
5. **Publish**: Submit the worksheet once `mapped_rows` is confirmed.

## Retrieved Lessons
- **Dependency-R11-R05**: Mapping requires period expansion and account indexing. Use `expand_period` and `index_accounts` before `map_lines`.
- **Expand-Group-Output**: Expand groups directly via `expand_period` when pre-expanded groups are missing.
- **Dependency-R11-R10**: Validate `period_expanded` and `account_index` prerequisites before mapping.

## Execution Checklist
1. **Load Dictionary**:  
   - Use `load_dictionary` to attach the account dictionary.  
   - Verify `dictionary_attached` appears in `available_outputs`.  

2. **Expand Period Group**:  
   - Execute `expand_period` to produce `period_expanded`.  
   - Confirm `period_expanded` is added to `available_outputs`.  

3. **Index Accounts**:  
   - Run `index_accounts` to create `account_index`.  
   - Ensure `account_index` exists before proceeding.  

4. **Map Lines**:  
   - Apply `map_lines` to assign reporting lines, generating `mapped_rows`.  
   - Validate `mapped_rows` appears in `available_outputs`.  

5. **Publish**:  
   - Use `publish` to submit the worksheet with `mapped_rows` as the deliverable.  
   - Confirm publication succeeds with no missing prerequisites.  

## Cautions
- **Prerequisite Checks**: Ensure `dictionary_attached` is present before indexing accounts.  
- **Group Expansion**: Expand `period_expanded` explicitly if not available in `starting_stock`.  
- **Resource Limits**: Monitor `remaining_calls` and `work_units` to avoid exceeding limits during expansion or mapping.  
- **No Redundant Steps**: Avoid expanding unused groups (e.g., `store_expanded`) unless required by the deliverable.  

Current observations and environment feedback always override this skill.