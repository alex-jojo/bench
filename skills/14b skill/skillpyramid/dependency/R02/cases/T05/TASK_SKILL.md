# Reporting-Line Assignment Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Hierarchical data processing to deliver `mapped_rows` by unlocking nested data layers, indexing accounts, and mapping reporting lines.  

## Possible Strategies  
1. Load account dictionary if missing.  
2. Expand account groups to unlock `source_rows`.  
3. Index accounts to create `account_index`.  
4. Map lines to postings to generate `mapped_rows`.  
5. Publish when deliverable is complete.  

## Retrieved Lessons  
- From *hierarchical-data-processing-workflow*: Sequential expansion and mapping are required for nested data.  
- From *dependency-r02-r06*: `load_dictionary` → `index_accounts` → `map_lines` is critical for reporting-line assignment.  
- From *dependency-r02-r10*: Expanding account groups is necessary to expose `source_rows` for mapping.  

## Execution Checklist  
1. **Check for dictionary**: If `dictionary_attached` is missing, use `load_dictionary`.  
2. **Expand account group**: Use `expand_account` to unlock `source_rows` (required for `map_lines`).  
3. **Index accounts**: Apply `index_accounts` (requires `dictionary_attached`).  
4. **Map lines**: Use `map_lines` to assign reporting lines to `source_rows`.  
5. **Verify output**: Confirm `mapped_rows` is in `available_outputs`.  
6. **Publish**: Submit via `publish` when deliverable is complete.  

## Cautions  
- Avoid reapplying single-use operations (e.g., re-expanding `account` after `account_expanded` exists).  
- Ensure `dictionary_attached` is present before `index_accounts`.  
- Aggregation (`aggregate`) is unnecessary unless `store_totals` is explicitly required.  
- If `source_rows` is missing, `expand_account` must be executed first.  

Current observations and environment feedback always override this skill.