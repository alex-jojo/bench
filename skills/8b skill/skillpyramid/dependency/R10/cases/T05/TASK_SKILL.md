# Reporting-Line Assignment for Financial Detail

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings to produce `mapped_rows` for financial reporting, leveraging account expansion and indexing.

## Possible Strategies
1. Load the account dictionary to enable account-level expansion.
2. Index source accounts to link them to supplier record keys.
3. Expand the account group to generate detailed account records.
4. Map original postings to reporting lines using the indexed accounts.
5. Publish the worksheet once `mapped_rows` is complete.

## Retrieved Lessons
- **`load_dictionary` is critical**: Attaching the account dictionary (`dictionary_attached`) enables account expansion and mapping (from `dependency-r10-r05`).  
- **Sequential expansion**: Expand account groups directly using `expand_account` when `store_expanded` is already available (from `dependency-r10-r03`).  
- **Indexing prerequisite**: `index_accounts` must precede `map_lines` to create the `account_index` needed for mapping (from `dependency-r10-r05`).  

## Execution Checklist
1. **Load Dictionary**:  
   - Use `load_dictionary` to attach the account dictionary.  
   - Verify `dictionary_attached` appears in `available_outputs`.  

2. **Index Accounts**:  
   - Execute `index_accounts` to build the `account_index`.  
   - Confirm `account_index` is in `available_outputs`.  

3. **Expand Account Group**:  
   - Apply `expand_account` to generate `account_expanded`.  
   - Check `account_expanded` is present in `available_outputs`.  

4. **Map Lines**:  
   - Run `map_lines` to assign reporting lines to original postings.  
   - Ensure `mapped_rows` is produced and available.  

5. **Publish**:  
   - Use `publish` to submit the worksheet with `mapped_rows` as the deliverable.  

## Cautions
- **Prerequisite dependency**: Missing `dictionary_attached` or `account_index` voids mapping and publication.  
- **Irreversible operations**: Reusing `expand_account` after `account_expanded` is available ends the order.  
- **Resource limits**: 5 work units and 7 calls must suffice for all steps and publication.  

Current observations and environment feedback always override this skill.