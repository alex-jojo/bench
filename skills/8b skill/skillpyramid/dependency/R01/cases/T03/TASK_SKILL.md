# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by loading the account dictionary, indexing source accounts, and mapping original postings to reporting lines, fulfilling the requirement to deliver original postings with assigned reporting lines.

## Possible Strategies
1. **Load Dictionary First**: Attach the account dictionary to enable mapping via `load_dictionary`.  
2. **Expand Account Group**: Use `expand_account` to expose `source_rows` required for `map_lines`.  
3. **Index Accounts**: Build the batch index linking source accounts to supplier keys via `index_accounts`.  
4. **Map Lines**: Assign reporting lines to postings using `map_lines` after ensuring prerequisites are met.  
5. **Publish**: Submit the worksheet with `mapped_rows` once complete.

## Retrieved Lessons
- **Dictionary Dependency**: `load_dictionary` is mandatory before mapping (from `dependency-r01-r05`).  
- **Group Expansion**: `expand_account` is required to uncover `source_rows` (from `dependency-r01-r05`).  
- **Indexing Prerequisite**: `index_accounts` must precede `map_lines` to link source data to records (from `dependency-r01-r06`).  
- **Single-Use Operations**: Avoid reapplying expansions or mappings once completed (from `dependency-r01-r11`).  

## Execution Checklist
1. **Check Dictionary Attachment**:  
   - Use `inspect` to confirm `dictionary_attached` is in `available_outputs`.  
   - If missing, void the candidate (dictionary is required for mapping).  

2. **Expand Account Group**:  
   - Execute `expand_account` to expose `source_rows`.  
   - Verify `account_expanded` appears in `available_outputs` via `inspect`.  

3. **Index Accounts**:  
   - Run `index_accounts` to build the batch index (`account_index`).  
   - Confirm `account_index` is in `available_outputs` after execution.  

4. **Map Lines**:  
   - Execute `map_lines` to assign reporting lines to postings.  
   - Validate `mapped_rows` appears in `available_outputs` via `inspect`.  

5. **Publish Results**:  
   - Use `publish` to submit the worksheet with `mapped_rows` as the final output.  
   - Ensure `mapped_rows` is the sole required output (no unnecessary aggregation).  

## Cautions
- **Prerequisite Failures**: Missing `dictionary_attached`, `account_expanded`, or `account_index` voids the candidate.  
- **Resource Limits**: Monitor remaining calls (max 8) and work units (max 6) to avoid exceeding limits.  
- **No Redundancy**: Do not re-express already expanded groups or re-map completed rows.  
- **Order Sensitivity**: Expansions and indexing must precede mapping; reordering risks voiding the candidate.  

Current observations and environment feedback always override this skill.