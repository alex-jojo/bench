# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by attaching the account dictionary, expanding the account group, indexing source accounts, and mapping reporting lines to original postings.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary to enable mapping via `load_dictionary`.  
2. **Expand Account Group**: Use `expand_account` to expose `source_rows` required for `map_lines`.  
3. **Index Accounts**: Build the batch index linking accounts to supplier keys using `index_accounts`.  
4. **Map Lines**: Assign reporting lines to postings with `map_lines` after ensuring prerequisites.  
5. **Publish**: Submit the worksheet with `mapped_rows` once complete.

## Retrieved Lessons
- **Dictionary Dependency**: `load_dictionary` is mandatory for `map_lines` (from `dependency-r01-r06`).  
- **Group Expansion**: `expand_account` unlocks `source_rows` needed for mapping (from `dependency-r01-r05`).  
- **Prerequisite Order**: Indexing (`index_accounts`) must follow group expansion (from `dependency-r01-r16`).  

## Execution Checklist
1. **Check Dictionary**: Ensure `dictionary_attached` is in `available_outputs` via `inspect`.  
2. **Expand Account**: Execute `expand_account` to generate `account_expanded` and unlock `source_rows`.  
3. **Verify Expansion**: Confirm `account_expanded` appears in `available_outputs` after expansion.  
4. **Index Accounts**: Run `index_accounts` to produce `account_index` for mapping.  
5. **Map Lines**: Use `map_lines` to generate `mapped_rows` using `account_index` and `source_rows`.  
6. **Publish**: Call `publish` when `mapped_rows` is in `available_outputs` and work units permit.  

## Cautions
- **Prerequisite Failures**: Missing `dictionary_attached` or failed expansion voids the workflow.  
- **Work Unit Limits**: Monitor remaining work units (initially 5) to avoid resource exhaustion.  
- **No Redundancy**: Do not re-express already expanded groups or reindex accounts.  

Current observations and environment feedback always override this skill.