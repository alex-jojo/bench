# Store Close Schedule Processing  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Hierarchical data aggregation to deliver one signed total per period, store, and reporting line via `store_totals`.  

## Possible Strategies  
Follow the sequential workflow:  
1. Load the account dictionary to enable indexing.  
2. Expand period and store groups to unlock nested data.  
3. Index accounts to link source accounts to supplier records.  
4. Map postings to reporting lines using indexed accounts.  
5. Aggregate mapped data into grouped totals.  
6. Publish once `store_totals` is materialized.  

## Retrieved Lessons  
- **dependency-r07-r05**: Indexing accounts (`index_accounts`) must precede mapping lines (`map_lines`) to ensure valid account linkage.  
- **hierarchical-data-materialization-workflow**: Sequential expansion (`expand_period`, `expand_store`) and dictionary integration (`load_dictionary`) are prerequisites for indexing and mapping.  
- **dependency-r07-r13**: Avoid expanding `store` without prior account indexing or dictionary attachment to prevent voided operations.  

## Execution Checklist  
1. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary (required for `index_accounts`).  
2. **Expand Period**: Apply `expand_period` to unlock period group data (needed for aggregation by period).  
3. **Expand Store**: Use `expand_store` to access `source_rows` (prerequisite for `map_lines`).  
4. **Index Accounts**: Run `index_accounts` to link source accounts to supplier records.  
5. **Map Lines**: Execute `map_lines` to assign reporting lines to postings (requires `source_rows` and `account_index`).  
6. **Aggregate**: Call `aggregate` to produce `store_totals` grouped by period, store, and reporting line.  
7. **Publish**: Submit via `publish` once `store_totals` is available.  

## Cautions  
- **Resource Constraints**: Use exactly 7 work units (1 per processing step). Avoid redundant operations to preserve work units.  
- **Order Dependency**: Expanding groups (`expand_period`, `expand_store`) must precede `index_accounts` and `map_lines`.  
- **Voided Operations**: Reusing tools (e.g., `index_accounts` after application) or applying tools with missing prerequisites (e.g., `map_lines` without `source_rows`) voids the candidate.  
- **Dictionary Dependency**: `index_accounts` requires `dictionary_attached` (from `load_dictionary`).  

Current observations and environment feedback always override this skill.