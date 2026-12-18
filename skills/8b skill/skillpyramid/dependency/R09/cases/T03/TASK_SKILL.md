# Reporting-Line Assignment with Mapping  
This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate `mapped_rows` by expanding the account group, loading the account dictionary, indexing source accounts, and mapping original postings to reporting lines.  

## Possible Strategies  
1. Expand the account group to unlock source rows.  
2. Load the account dictionary to establish account-to-reporting-line mappings.  
3. Index source accounts to link postings to supplier records.  
4. Apply `map_lines` to assign reporting lines to original postings.  
5. Publish `mapped_rows` once all prerequisites are satisfied.  

## Retrieved Lessons  
- **dependency-r09-r17**: Requires loading the dictionary and expanding groups before `map_lines`.  
- **dependency-r09-r10**: Group expansions (account, period, store) are independent and can occur in any order.  
- **dependency-r09-r06**: Skipping prerequisites like dictionary loading or group expansions blocks mapping.  

## Execution Checklist  
1. **Expand Account Group**: Use `expand_account` to produce `account_expanded`.  
   - Verify `account_expanded` appears in `available_outputs`.  
2. **Load Dictionary**: Apply `load_dictionary` to create `dictionary_attached`.  
   - Confirm `dictionary_attached` is in `available_outputs`.  
3. **Index Accounts**: Use `index_accounts` to generate `account_index`.  
   - Ensure `account_index` is present in `available_outputs`.  
4. **Map Postings**: Execute `map_lines` to produce `mapped_rows`.  
   - Check `mapped_rows` appears in `available_outputs` after success.  
5. **Publish Output**: Call `publish` to submit `mapped_rows` as the deliverable.  
   - Verify publication completes without errors.  

## Cautions  
- Missing `dictionary_attached` or unexpanded groups invalidates `map_lines`.  
- Reusing `expand_account`, `load_dictionary`, or `map_lines` after success voids the candidate.  
- Ensure `work_units` remain sufficient (minimum 1 unit required for `map_lines`).  
- If `mapped_rows` is missing, recheck all prerequisites before retrying.  

Current observations and environment feedback always override this skill.