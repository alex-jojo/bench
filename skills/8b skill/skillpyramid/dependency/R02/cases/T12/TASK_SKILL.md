# Year-End Adjustment Mapping Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate `mapped_rows` by expanding account/store groups and mapping source rows to reporting lines, preserving the year-end adjustment batch's entries.  

## Possible Strategies  
1. Verify `dictionary_attached` and `account_index` are available from starting stock.  
2. Expand `account` and `store` groups to unlock `source_rows` if not already present.  
3. Use `map_lines` to assign reporting lines to `source_rows`, ensuring batch entries remain intact.  
4. Publish `mapped_rows` once validated.  

## Retrieved Lessons  
- **load-dictionary-and-index-accounts**: Confirms foundational setup with `dictionary_attached` and `account_index`.  
- **dependency-r02-r08**: Prioritizes sequential expansion of period/store/account groups.  
- **dependency-r02-r06**: Uses `map_lines` directly after ensuring prerequisites are met.  

## Execution Checklist  
1. **Verify Prerequisites**:  
   - Confirm `dictionary_attached` and `account_index` are in `available_outputs`.  
   - Check if `source_rows` exist (if not, expand `account` and `store`).  
2. **Expand Groups**:  
   - If `source_rows` are missing:  
     - Apply `expand_account` to unlock `source_rows`.  
     - Apply `expand_store` if store grouping is required.  
3. **Map Lines**:  
   - Apply `map_lines` to assign reporting lines to `source_rows`, producing `mapped_rows`.  
4. **Publish**:  
   - Use `publish` to submit the worksheet once `mapped_rows` is confirmed in `available_outputs`.  

## Cautions  
- Avoid redundant expansions (e.g., skip `expand_period` if `period_expanded` is already present).  
- Ensure `source_rows` are accessible before mapping to prevent workflow failure.  
- Preserve batch entries by avoiding aggregation (`store_totals`) until final verification.  
- Do not apply `map_lines` without `dictionary_attached` or `account_index`.  

Current observations and environment feedback always override this skill.