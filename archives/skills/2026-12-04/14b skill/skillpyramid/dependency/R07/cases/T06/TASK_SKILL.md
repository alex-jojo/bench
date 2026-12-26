# Store Close Schedule Processing  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Hierarchical data aggregation: Deliver `store_totals` by grouping postings across periods, stores, and reporting lines while respecting work unit constraints.  

## Possible Strategies  
1. **Verify period expansion**: Confirm `period_expanded` is in starting_stock (already provided).  
2. **Expand store groups**: Unlock `source_rows` via `expand_store` (required for `map_lines`).  
3. **Index accounts**: Use `index_accounts` to link source accounts to supplier records (requires `dictionary_attached`).  
4. **Map postings**: Assign reporting lines to postings via `map_lines` (requires `source_rows` and `account_index`).  
5. **Aggregate**: Generate `store_totals` by grouping mapped rows (requires `mapped_rows`).  
6. **Publish**: Submit worksheet once `store_totals` is materialized.  

## Retrieved Lessons  
- **dependency-r07-r07**: Core sequence (`index_accounts` → `map_lines` → `aggregate`) is valid when `dictionary_attached` is present and `source_rows` are accessible.  
- **dependency-r07-r05**: `expand_store` is required to expose `source_rows` for `map_lines`; `index_accounts` must precede `map_lines`.  
- **hierarchical-data-materialization-workflow**: Group expansion (`expand_store`) must precede indexing and mapping.  

## Execution Checklist  
1. **Check dictionary status**:  
   - If `dictionary_attached` is missing, apply `load_dictionary` (costs 1 work unit).  
2. **Expand store groups**:  
   - Apply `expand_store` to unlock `source_rows` (costs 1 work unit).  
3. **Index accounts**:  
   - Apply `index_accounts` to create `account_index` (costs 1 work unit).  
4. **Map postings**:  
   - Apply `map_lines` to generate `mapped_rows` (costs 1 work unit).  
5. **Aggregate**:  
   - Apply `aggregate` to produce `store_totals` (costs 1 work unit).  
6. **Publish**:  
   - Confirm `store_totals` is in `available_outputs`, then apply `publish` (costs 0 work units).  

## Cautions  
- **Work unit budget**: 6 units are available; avoid redundant operations (e.g., reusing `expand_store` after failure).  
- **Prerequisite dependencies**:  
  - `map_lines` requires `source_rows` (from `expand_store`) and `account_index` (from `index_accounts`).  
  - `aggregate` requires `mapped_rows`.  
- **Dictionary dependency**: `index_accounts` fails if `dictionary_attached` is missing.  
- **Voided operations**: Reusing a tool after application voids the candidate; sequence operations carefully.  

Current observations and environment feedback always override this skill.