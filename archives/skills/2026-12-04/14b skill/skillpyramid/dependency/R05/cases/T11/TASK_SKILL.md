# Source Posting Registration Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Materialize `source_rows` with period, store, source account, and signed amount fields from worksheet expansions while conserving work units and calls.  

## Possible Strategies  
1. **Unlock required expansions**: Use `expand_store` to generate `store_expanded`, which is critical for `source_rows` availability (per dependency-r05-r20).  
2. **Validate completeness**: After expansion, inspect the worksheet to confirm `source_rows` contains all required fields (period, store, account, signed amount).  
3. **Publish directly**: If `source_rows` meets deliverable criteria, use `publish` without redundant steps like `map_lines` or `aggregate`, as they are not required for this task.  

## Retrieved Lessons  
- **dependency-r05-r20**: Expanding the store group (`expand_store`) is necessary to unlock `source_rows`. However, even with `source_rows` available, publication may fail if data fields are incomplete (e.g., missing period or store details).  
- **expansion-tool-selection-and-application-for-output-materialization**: Directly apply `expand_store` to generate `store_expanded`, ensuring no redundant expansions (e.g., `expand_period` or `expand_account`) unless explicitly required by the deliverable.  
- **group-expansion-output-materialization**: Confirm that `source_rows` is materialized only after `store_expanded` is applied and that no prior steps (e.g., `map_lines`) are needed for this specific deliverable.  

## Execution Checklist  
1. **Inspect available outputs**: Use `inspect` to confirm `source_rows` is not already present.  
2. **Expand store group**: Apply `expand_store` to generate `store_expanded` (consumes 1 work unit and 1 call).  
3. **Re-inspect worksheet**: Verify `source_rows` is now available and contains period, store, source account, and signed amount data.  
4. **Publish deliverable**: Use `publish` to submit the worksheet if `source_rows` meets all requirements.  

## Cautions  
- **Avoid redundant expansions**: Do not apply `expand_period` or `expand_account` unless `source_rows` lacks critical fields (e.g., period or store data). This conserves work units and calls.  
- **Validate data completeness**: Even if `source_rows` is present, publication may fail if fields like period or store are missing. Use `inspect` to confirm data integrity before publishing.  
- **Work unit constraints**: With only 2 work units available, prioritize `expand_store` over other steps like `map_lines` or `aggregate`, which are not required for this deliverable.  

Current observations and environment feedback always override this skill.