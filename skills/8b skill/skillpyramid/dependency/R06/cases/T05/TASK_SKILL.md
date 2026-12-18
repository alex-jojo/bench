# Reporting-Line Assignment for Mapped Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts to produce the required `mapped_rows` output for financial reporting.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary to the workbook using `load_dictionary` to enable account mapping.  
2. **Index Accounts**: Build the batch index linking source accounts to supplier record keys via `index_accounts`.  
3. **Expand Store**: Open the store group using `expand_store` to unlock source data required for mapping.  
4. **Map Lines**: Assign reporting lines to original postings with `map_lines`, using prerequisites from prior steps.  
5. **Publish**: Submit the worksheet once `mapped_rows` is complete.  

## Retrieved Lessons
- **Dependency Chain**: `map_lines` requires `account_index` (from `index_accounts`) and `store_expanded` (from `expand_store`) as prerequisites (dependency-r06-r05).  
- **Dictionary Requirement**: `index_accounts` depends on `dictionary_attached`, which must be created via `load_dictionary` (dependency-r06-r06).  
- **Group Expansion**: `expand_store` is critical for unlocking source data, while `expand_period` or `expand_account` are not required here (dependency-r06-r08).  

## Execution Checklist
- **Check Starting Stock**: Confirm `account_expanded` is available from `starting_stock`.  
- **Load Dictionary**: Execute `load_dictionary` to produce `dictionary_attached` (missing in `initially_missing_outputs`).  
- **Index Accounts**: Run `index_accounts` to generate `account_index` (prerequisite for `map_lines`).  
- **Expand Store**: Apply `expand_store` to create `store_expanded` (required for source data access).  
- **Map Lines**: Use `map_lines` to assign reporting lines, producing `mapped_rows` (target output).  
- **Publish**: Invoke `publish` only when `mapped_rows` is complete and no prerequisites are missing.  

## Cautions
- **Prerequisite Order**: Do not skip `load_dictionary` or `expand_store`, as they are critical for `index_accounts` and `map_lines`.  
- **Work Unit Limits**: Monitor remaining work units (5 available) and calls (7 remaining) to avoid exceeding limits.  
- **Invalid Operations**: Avoid using `aggregate` or `expand_period` unless explicitly required, as they are unrelated to `mapped_rows`.  
- **State Checks**: Verify `dictionary_attached` and `store_expanded` are present before executing `map_lines`.  

Current observations and environment feedback always override this skill.