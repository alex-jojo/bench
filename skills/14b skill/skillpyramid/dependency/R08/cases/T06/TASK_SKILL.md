# Generate Store Totals by Period, Store, and Reporting Line  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Data-aggregation task to deliver `store_totals` by grouping postings per period, store, and reporting line.  

## Possible Strategies  
1. Expand store and account groups to unlock source rows.  
2. Index accounts and load dictionary if required for mapping.  
3. Map postings to reporting lines.  
4. Aggregate by period/store/line to produce `store_totals`.  
5. Validate deliverable and publish.  

## Retrieved Lessons  
- **dependency-r08-r08**: Expanding groups (`expand_store`, `expand_account`) unlocks `source_rows`, which are prerequisites for mapping and aggregation.  
- **dependency-r08-r06**: Mapping requires `index_accounts` → `load_dictionary` → `map_lines` sequence to assign reporting lines.  
- **data-preparation-workflow**: Aggregation (`aggregate`) must follow mapping (`map_lines`) to generate `store_totals`.  

## Execution Checklist  
1. **Check for missing expansions**:  
   - If `store_expanded` or `account_expanded` are missing, apply `expand_store` and `expand_account` to unlock `source_rows`.  
2. **Ensure dictionary and index are attached**:  
   - If `dictionary_attached` or `account_index` are missing, apply `index_accounts` followed by `load_dictionary`.  
3. **Map postings**:  
   - Use `map_lines` to assign reporting lines to postings (requires `source_rows` and `dictionary_attached`).  
4. **Aggregate**:  
   - Use `aggregate` to produce `store_totals` by grouping on period, store, and reporting line.  
5. **Publish**:  
   - Confirm `store_totals` is in `available_outputs` and call `publish` to finalize.  

## Cautions  
- Avoid reusing supplier outputs (e.g., `period_expanded`) if they might void the candidate.  
- Verify `source_rows` exist before mapping; `map_lines` without them will fail.  
- Monitor work units: 6 units available; avoid redundant steps (e.g., skipping `expand_store` if `source_rows` are already present).  
- If `store_totals` appears in `available_outputs` prematurely, do not publish until aggregation completes.  

Current observations and environment feedback always override this skill.