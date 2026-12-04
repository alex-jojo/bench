# Source Posting Register Processing  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Process worksheet data to deliver one original posting per row with period, store, source account, and signed amount.  

## Possible Strategies  
1. Expand store group to generate `source_rows` (per dependency-r07-r20).  
2. Verify `source_rows` availability before publication.  
3. Avoid unnecessary steps like mapping or aggregation (not required for this deliverable).  

## Retrieved Lessons  
- **dependency-r07-r20**: Expanding `store` is critical for generating `source_rows`.  
- **dependency-r07-r13**: Ensure prerequisites for `expand_store` are met (e.g., dictionary attached, account indexing if needed).  
- **dependency-r07-r10**: Map lines and index accounts may be irrelevant here, as deliverable does not require `mapped_rows`.  

## Execution Checklist  
1. **Inspect** available outputs to confirm `source_rows` is missing.  
2. **Expand store** (`expand_store`) to unlock `source_rows`.  
3. **Verify** `source_rows` contains period, store, account, and signed amount data.  
4. **Publish** once `source_rows` is available and meets deliverable criteria.  

## Cautions  
- Do not apply `map_lines` or `aggregate` unless deliverable explicitly requires `mapped_rows` or `store_totals`.  
- Ensure `dictionary_attached` is present (check starting_stock or use `load_dictionary` if missing).  
- Avoid exceeding work_units (2) or calls (4). Prioritize minimal steps.  

Current observations and environment feedback always override this skill.