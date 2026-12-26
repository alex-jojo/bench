# Reporting Line Mapping Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Data Mapping and Publication: Deliver `mapped_rows` by assigning reporting lines to original postings, using available starting stock and required outputs.  

## Possible Strategies  
Follow the sequence:  
1. Reuse `index-accounts-for-account-index` to generate `account_index` if missing.  
2. Expand account groups to unlock `source_rows`.  
3. Map source postings to reporting lines using `map_lines`.  
4. Publish when `mapped_rows` is available.  

## Retrieved Lessons  
- **dependency-r10-r05**: Confirms the optimal sequence `index-accounts → expand-account → map-lines → publish` completes the task in 4 calls.  
- **index-accounts-for-account-index**: Requires `source_rows` and `dictionary_attached` to generate `account_index`, a prerequisite for account expansion.  
- **dependency-r10-r13**: Emphasizes prerequisite checks for expansions (e.g., `expand_account` fails without `account_index`).  

## Execution Checklist  
1. **Verify `account_index` availability**:  
   - If missing, reuse `index-accounts-for-account-index` (requires `source_rows` and `dictionary_attached`).  
   - Confirm `account_index` appears in `available_outputs`.  

2. **Expand account group**:  
   - Apply `expand_account` tool to unlock `source_rows`.  
   - Ensure `source_rows` is present before proceeding.  

3. **Map source postings**:  
   - Apply `map_lines` tool to assign reporting lines, producing `mapped_rows`.  
   - Verify `mapped_rows` exists in `available_outputs`.  

4. **Publish deliverable**:  
   - Execute `publish` when `mapped_rows` is present and no prerequisites are unmet.  

## Cautions  
- **Prerequisite failures**: `expand_account` and `map_lines` will void the candidate if dependencies (e.g., `account_index`, `source_rows`) are missing.  
- **Resource limits**: Ensure sufficient work units (4 available) for required operations.  
- **Avoid redundancy**: Do not reapply `expand_period` or `expand_store`—they are irrelevant to `mapped_rows` generation.  
- **Publication timing**: Only publish when `mapped_rows` is confirmed and no unmet dependencies exist.  

Current observations and environment feedback always override this skill.