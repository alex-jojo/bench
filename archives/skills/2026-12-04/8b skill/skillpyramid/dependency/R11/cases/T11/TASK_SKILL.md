# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source_rows by expanding missing groups, indexing accounts, and mapping lines to fulfill the deliverable of one original posting per row with period, store, source account, and signed amount.

## Possible Strategies
1. Expand missing groups (period and store) using `expand-group-output` since `account_expanded` is already available.
2. Load dictionary to enable account indexing if not already attached.
3. Index accounts to link source accounts to supplier keys.
4. Map lines to original postings using `map_lines` to generate `mapped_rows` (which replaces `source_rows` per common_instructions).
5. Verify all required outputs are present before publishing.

## Retrieved Lessons
- **expand-group-output**: Expand period and store groups to unlock metadata for source_rows.
- **dependency-r11-r06**: Load dictionary, index accounts, and map lines if `mapped_rows` is the target output.
- **dependency-r11-r05**: Ensure `account_expanded` and `store_expanded` are available before mapping.

## Execution Checklist
1. **Expand Period Group**:  
   - Use `expand_period` to produce `period_expanded` (missing from initially_missing_outputs).  
   - Verify `period_expanded` appears in `available_outputs` after expansion.  

2. **Expand Store Group**:  
   - Use `expand_store` to produce `store_expanded` (missing from initially_missing_outputs).  
   - Confirm `store_expanded` is added to `available_outputs`.  

3. **Load Dictionary**:  
   - Execute `load_dictionary` to attach the account dictionary (required for account indexing).  
   - Ensure `dictionary_attached` is in `available_outputs` post-operation.  

4. **Index Accounts**:  
   - Run `index_accounts` to build the account index linking source accounts to supplier keys.  
   - Validate `account_index` exists in `available_outputs`.  

5. **Map Lines**:  
   - Apply `map_lines` to assign reporting lines to original postings, generating `mapped_rows`.  
   - Confirm `mapped_rows` appears in `available_outputs`.  

6. **Publish**:  
   - Submit the worksheet with `mapped_rows` as the deliverable (since `source_rows` are replaced by mapping).  
   - Ensure publication succeeds with no missing prerequisites or errors.  

## Cautions
- **Resource Limits**: Only 2 work_units and 4 remaining_calls are available; avoid redundant operations.  
- **Prerequisite Checks**: Ensure `dictionary_attached` is present before indexing accounts.  
- **No Redundant Expansions**: Skip expanding `account_expanded` as it is already in starting_stock.  
- **Output Replacement**: `mapped_rows` replaces `source_rows` per common_instructions; confirm this aligns with the target deliverable.  
- **Order Dependency**: Indexing accounts must occur before mapping lines to avoid errors.  

Current observations and environment feedback always override this skill.