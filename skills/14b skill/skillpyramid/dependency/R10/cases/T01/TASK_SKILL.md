# Generate Account Index  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Produce the `account_index` output by mapping source account codes to supplier record keys using the `index_accounts` tool.  

## Possible Strategies  
Directly apply the `index_accounts` tool once the prerequisites (`source_rows` and `dictionary_attached`) are available. Reuse prior steps to minimize calls and ensure the deliverable is met efficiently.  

## Retrieved Lessons  
- **index-accounts-for-account-index**: Direct account index generation using `index_accounts` requires `source_rows` and `dictionary_attached`.  
- **dependency-r10-r04**: If `dictionary_attached` and `base_worksheet` are present, `index_accounts` can be applied directly.  
- **dependency-r10-r05**: Prioritize reusing shared operations to avoid redundant expansions or mappings.  

## Execution Checklist  
1. **Check prerequisites**:  
   - If `dictionary_attached` is missing, apply `load_dictionary` to attach the account dictionary.  
   - If `source_rows` is missing, apply `expand_account` to unlock source data from the base worksheet.  
2. **Apply `index_accounts`**:  
   - Once `source_rows` and `dictionary_attached` are available, execute `index_accounts` to generate `account_index`.  
3. **Verify output**:  
   - Confirm `account_index` is present in `available_outputs` and matches the required deliverable format.  
4. **Publish**:  
   - Execute `publish` to submit the worksheet once `account_index` is confirmed.  

## Cautions  
- Ensure `dictionary_attached` and `source_rows` are available before applying `index_accounts` to avoid voiding the candidate.  
- Monitor work units: `load_dictionary`, `expand_account`, and `index_accounts` each consume one work unit. With only 2 units available, avoid redundant steps (e.g., skip `expand_account` if `source_rows` is already present).  
- If `index_accounts` fails due to missing prerequisites, recheck `dictionary_attached` and `source_rows` availability before retrying.  

Current observations and environment feedback always override this skill.