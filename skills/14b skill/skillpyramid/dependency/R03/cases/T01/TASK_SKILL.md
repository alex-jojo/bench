# Account Index Delivery  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Data-indexing task to deliver an account index linking source accounts to supplier record keys.  

## Possible Strategies  
Use `index_accounts` directly if prerequisites are met; otherwise, expand account groups to expose source data first. Prioritize efficiency with limited work units.  

## Retrieved Lessons  
- **dependency-r03-r04**: If `dictionary_attached` is present, `index_accounts` alone suffices for `account_index`.  
- **dependency-r03-r02**: Ensure `dictionary_attached` is available before expanding account groups.  

## Execution Checklist  
1. **Verify dictionary_attached**: If missing, use `load_dictionary` (1 work unit).  
2. **Apply index_accounts**: Directly generate `account_index` if prerequisites are met (1 work unit).  
3. **Publish**: Confirm `account_index` meets deliverable requirements and submit.  

## Cautions  
- **Work unit constraints**: Only 2 work units are available. Avoid redundant steps like `expand_account` unless absolutely necessary.  
- **Prerequisites**: Ensure `dictionary_attached` is loaded before `index_accounts` to avoid voiding the candidate.  
- **Missing account_expanded**: If `account_expanded` is required for `index_accounts`, this approach may fail. Proceed with caution and validate worksheet state.  

Current observations and environment feedback always override this skill.