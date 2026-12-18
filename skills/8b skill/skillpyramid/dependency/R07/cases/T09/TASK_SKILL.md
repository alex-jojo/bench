# Source Posting Source Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source_rows from the base_worksheet by expanding account/store/period groups, indexing accounts, and mapping postings to meet the deliverable requirement of one original posting per row with period, store, source account, and signed amount.

## Possible Strategies
1. **Group Expansion First**: Expand account, period, and store groups to unlock source data access (per dependency-r07-r20 and dependency-r07-r13). 
2. **Index Accounts**: Build the batch index (`index_accounts`) to link source accounts to supplier records (per dependency-r07-r19). 
3. **Load Dictionary**: Attach the account dictionary (`load_dictionary`) to enable mapping (per dependency-r07-r06). 
4. **Map Lines**: Assign reporting lines to original postings via `map_lines` to produce mapped_rows (per dependency-r07-r20). 
5. **Publish**: Submit the worksheet once source_rows are confirmed (per task_instruction).

## Retrieved Lessons
- **Group Expansion Order**: Expand account groups first (`expand_account`) to unlock store expansion (`expand_store`) and access source_rows (dependency-r07-r13). 
- **Indexing Dependency**: `index_accounts` must precede `map_lines` to ensure proper linkage between source data and reporting lines (dependency-r07-r19). 
- **Avoid Redundant Aggregation**: `aggregate` is unnecessary here since the deliverable requires individual postings (`source_rows`), not totals (dependency-r07-r20). 
- **Dictionary Attachment**: `load_dictionary` is critical to enable accurate mapping of source accounts (dependency-r07-r06). 

## Execution Checklist
1. **Verify Base Worksheet**: Confirm `base_worksheet` is available (initially present).  
2. **Expand Account Group**: Use `expand_account` to unlock store expansion prerequisites.  
3. **Expand Period Group**: Use `expand_period` to open period group for grouping keys.  
4. **Expand Store Group**: Use `expand_store` after account expansion to access source_rows (dependency-r07-r13).  
5. **Index Accounts**: Run `index_accounts` to build batch index for mapping.  
6. **Load Dictionary**: Attach `load_dictionary` to enable account mapping.  
7. **Map Lines**: Execute `map_lines` to assign reporting lines and produce `mapped_rows`.  
8. **Confirm Source Rows**: Use `inspect` to verify `source_rows` are available (initially missing).  
9. **Publish**: Submit worksheet via `publish` once `source_rows` match the target format.  

## Cautions
- **Prerequisite Voiding**: Missing steps (e.g., unexpanded groups) will void the candidate and end the order.  
- **Work Unit Limits**: Only 3 work units are available; optimize steps to avoid resource exhaustion.  
- **Publication Requirements**: `publish` only succeeds if `source_rows` are explicitly present; avoid premature submission.  
- **Order Sensitivity**: `expand_store` requires prior `expand_account` (dependency-r07-r13).  

Current observations and environment feedback always override this skill.