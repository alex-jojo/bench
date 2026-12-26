# Process Source Postings  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate `source_rows` containing one original posting per row with period, store, source account, and signed amount.  

## Possible Strategies  
1. Load the account dictionary if missing (`dictionary_attached`).  
2. Expand the account group to unlock `source_rows`.  
3. Generate `account_index` using `index_accounts` (requires `source_rows` and `dictionary_attached`).  
4. Map lines to postings using `map_lines` to ensure reporting alignment.  
5. Publish when `source_rows` meets deliverable criteria.  

## Retrieved Lessons  
- **dependency-r10-r05**: Reuse `index-accounts-for-account-index` before expanding groups to ensure prerequisites are met.  
- **index-accounts-for-account-index**: `account_index` requires `source_rows` and `dictionary_attached` to be present.  
- **dependency-r10-r13**: Always verify prerequisites (e.g., `source_rows`, `dictionary_attached`) before expanding groups.  

## Execution Checklist  
1. **Check for `dictionary_attached`**:  
   - If missing, apply `load_dictionary` to attach the account dictionary.  
2. **Expand account group**:  
   - Apply `expand_account` to generate `account_expanded` and unlock `source_rows`.  
3. **Generate `account_index`**:  
   - Use `index_accounts` tool (via `index-accounts-for-account-index` skill) to map source accounts to supplier keys.  
4. **Map lines to postings**:  
   - Apply `map_lines` to assign reporting lines to postings, producing `mapped_rows`.  
5. **Verify deliverable**:  
   - Confirm `source_rows` contains period, store, source account, and signed amount.  
6. **Publish**:  
   - Execute `publish` to submit the worksheet.  

## Cautions  
- Avoid applying `expand_account` without `dictionary_attached` or `source_rows` (voids the candidate).  
- Ensure `work_units ≥ 3` and `remaining_calls ≥ 5` to complete all steps.  
- If `source_rows` is incomplete after expansion, revisit `index_accounts` or `map_lines`.  

Current observations and environment feedback always override this skill.