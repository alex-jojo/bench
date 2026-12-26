# Expand-Map-Aggregate for Store Totals  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Process financial worksheet data to deliver store totals grouped by period, store, and reporting line.  

## Possible Strategies  
1. Expand store and period groups to unlock `source_rows` (prerequisite for mapping).  
2. Load the account dictionary to enable `map_lines`.  
3. Map original postings to reporting lines, producing `mapped_rows`.  
4. Aggregate `mapped_rows` by period, store, and line to generate `store_totals`.  
5. Publish when `store_totals` is available.  

## Retrieved Lessons  
- **group-expansion-for-output-unlocking**: Expanding `store` and `period` groups is critical to unlock `source_rows`, which is required for `map_lines`.  
- **dependency-r12-r20**: Avoid applying `map_lines` or `aggregate` prematurely; ensure `source_rows` is available before mapping.  
- **dependency-r12-r10**: `load_dictionary` must precede `map_lines` to ensure reporting line assignments are valid.  

## Execution Checklist  
1. **Verify missing outputs**: Confirm `source_rows`, `dictionary_attached`, and `mapped_rows` are absent in `available_outputs`.  
2. **Expand store and period groups**:  
   - Apply `expand_store` and `expand_period` to unlock `source_rows`.  
   - Ensure no prior expansions conflict (e.g., no `map_lines` or `aggregate` applied yet).  
3. **Load account dictionary**:  
   - Apply `load_dictionary` to attach the account dictionary (`dictionary_attached`).  
4. **Map lines**:  
   - Apply `map_lines` to assign reporting lines to `source_rows`, producing `mapped_rows`.  
   - Confirm `mapped_rows` appears in `available_outputs`.  
5. **Aggregate**:  
   - Apply `aggregate` with grouping keys `period`, `store`, and `reporting_line` to produce `store_totals`.  
6. **Publish**:  
   - Confirm `store_totals` is present and no conflicting operations (e.g., reused expansions) have occurred.  
   - Apply `publish` to submit the worksheet.  

## Cautions  
- **Single-use operations**: Reusing `expand_store`, `expand_period`, or `map_lines` will void the candidate.  
- **Prerequisite checks**: Never apply `map_lines` or `aggregate` without confirming `source_rows` and `dictionary_attached` are available.  
- **Resource limits**: Use 7 work units and 9 calls efficiently; avoid redundant steps (e.g., skipping `load_dictionary` if `dictionary_attached` is already present).  
- **Order dependency**: `load_dictionary` must precede `map_lines`; reordering may fail.  

Current observations and environment feedback always override this skill.