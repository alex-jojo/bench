# Generate Mapped Rows for Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `mapped_rows` by attaching the account dictionary, indexing source accounts, expanding required groups, and mapping original postings to reporting lines.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary to the workbook using `load_dictionary` to enable account mapping.
2. **Index Accounts**: Build the `account_index` via `index_accounts` to link source accounts to supplier records.
3. **Expand Groups**: Expand period and store groups using `expand_period` and `expand_store` to unlock necessary outputs.
4. **Map Lines**: Apply `map_lines` with the `account_index` and expanded groups to generate `mapped_rows`.
5. **Publish**: Submit the worksheet if `mapped_rows` is available in `available_outputs`.

## Retrieved Lessons
- **Critical Dependency**: `map_lines` requires `account_index` (from `index_accounts`) and expanded groups (`period_expanded`, `store_expanded`) as prerequisites (dependency-r06-r16).
- **Group Expansion**: Expanding period and store groups is necessary for `mapped_rows` generation (dependency-r06-r10).
- **Work Unit Efficiency**: The sequence uses 5 work units (load_dictionary, index_accounts, expand_period, expand_store, map_lines) matching the available resource limit.

## Execution Checklist
- **Check Prerequisites**: Confirm `dictionary_attached` is available (initially present in starting_stock).  
- **Load Dictionary**: Use `load_dictionary` to attach the account dictionary.  
- **Index Accounts**: Execute `index_accounts` to produce `account_index`.  
- **Expand Groups**: Apply `expand_period` and `expand_store` to generate `period_expanded` and `store_expanded`.  
- **Map Lines**: Run `map_lines` with `account_index` to create `mapped_rows`.  
- **Verify Output**: Ensure `mapped_rows` appears in `available_outputs`.  
- **Publish**: Use `publish` to submit the worksheet if all prerequisites are met.

## Cautions
- **Single-Use Tools**: Reapplying `expand_period`/`expand_store` after outputs are available voids the candidate.  
- **Prerequisite Order**: `index_accounts` must precede `map_lines`; missing `account_index` causes failure (dependency-r06-r16).  
- **Work Unit Limit**: The sequence consumes all 5 work units; no retries allowed.  
- **Group Expansion**: Only expand period and store groups; `expand_account` is redundant as `account_expanded` is already in starting_stock.  

Current observations and environment feedback always override this skill.