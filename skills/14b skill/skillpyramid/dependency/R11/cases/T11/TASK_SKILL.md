# Source Posting Register Processor  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate `source_rows` by expanding period groups and ensuring prerequisite account indexing, fulfilling the deliverable of one original posting per row with period, store, source account, and signed amount.  

## Possible Strategies  
1. Reuse account indexing if required (via `index_accounts`) before expanding groups.  
2. Expand period groups to unlock `source_rows` if deliverable requires raw postings.  
3. Publish directly if `source_rows` meets deliverable requirements.  

## Retrieved Lessons  
- **dependency-r11-r08**: Expanding period groups can generate `source_rows` directly if `dictionary_attached` and `base_worksheet` are available.  
- **dependency-r11-r05**: Indexing accounts (`index_accounts`) is often required before mapping, but not explicitly for `source_rows` generation.  
- **dependency-r11-r02**: Store expansion is not required here since the deliverable focuses on `source_rows`, not grouped totals.  

## Execution Checklist  
1. **Check prerequisites**:  
   - Confirm `base_worksheet` and `account_expanded` are in `starting_stock` (already present per task instruction).  
   - Verify `dictionary_attached` is available (via `load_dictionary` if missing).  

2. **Generate account index if needed**:  
   - If `account_index` is missing, run `index_accounts` (requires `dictionary_attached`).  
   - *Note: Skip if `account_expanded` already includes necessary indexing (context-dependent).*  

3. **Expand period group**:  
   - Apply `expand_period` to unlock `source_rows` (directly generates required output).  

4. **Validate deliverable**:  
   - Confirm `source_rows` appears in `available_outputs` with period, store, source account, and signed amount data.  

5. **Publish**:  
   - Submit worksheet via `publish` when `source_rows` meets deliverable requirements.  

## Cautions  
- **Work unit constraints**: Only 2 work units available. Avoid redundant steps like `expand_store` or `map_lines` unless explicitly required.  
- **Account index dependency**: If `account_index` is missing and `dictionary_attached` is not in `starting_stock`, `index_accounts` may fail. Prioritize `load_dictionary` if needed.  
- **No mapping required**: The deliverable focuses on `source_rows`, not `mapped_rows`. Skip `map_lines` unless `source_rows` lacks required fields.  

Current observations and environment feedback always override this skill.