# Reporting-Line Mapping Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Deliver original postings with reporting lines assigned to source accounts by leveraging pre-supplied expanded groups and required tools.  

## Possible Strategies  
1. **Load Dictionary**: Attach the account dictionary to unlock mapping capabilities.  
2. **Index Accounts**: Build the batch index to link source accounts to supplier records.  
3. **Map Lines**: Assign reporting lines to original postings using the dictionary and index.  
4. **Publish**: Submit the worksheet once `mapped_rows` is achieved.  

## Retrieved Lessons  
- **Load Dictionary First**: `load_dictionary` is a prerequisite for `map_lines` (dependency-r12-r17).  
- **Skip Unnecessary Expansions**: Starting stock includes `account_expanded`, so `expand_account` is unnecessary (dependency-r12-r06).  
- **Direct Mapping**: `map_lines` requires `account_index` and `dictionary_attached` (dependency-r12-r05).  

## Execution Checklist  
1. **Check Initial State**: Confirm `base_worksheet` and `account_expanded` are available (starting_stock).  
2. **Load Dictionary**:  
   - Use `load_dictionary` to attach the account dictionary.  
   - Verify `dictionary_attached` appears in available_outputs.  
3. **Index Accounts**:  
   - Apply `index_accounts` to generate `account_index`.  
   - Confirm `account_index` is in available_outputs.  
4. **Map Lines**:  
   - Execute `map_lines` to produce `mapped_rows`.  
   - Ensure `mapped_rows` is present in available_outputs.  
5. **Publish**:  
   - Call `publish` to submit the worksheet.  
   - Validate `mapped_rows` is the sole deliverable.  

## Cautions  
- **Prerequisite Failures**: Missing `dictionary_attached` or `account_index` voids the order (dependency-r12-r17).  
- **Work Unit Limits**: Use 3 work units (load_dictionary, index_accounts, map_lines) to leave 2 units for contingencies.  
- **No Redundant Steps**: Avoid expanding groups (e.g., `expand_period`) unless required by missing prerequisites.  

Current observations and environment feedback always override this skill.