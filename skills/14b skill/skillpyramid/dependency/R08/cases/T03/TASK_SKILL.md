# Reporting Line Mapping Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Data-mapping task to generate `mapped_rows` by assigning reporting lines to original postings, ensuring prerequisites like `source_rows` and `dictionary_attached` are met.  

## Possible Strategies  
1. Expand account/period/store groups to unlock `source_rows` (per dependency-r08-r08).  
2. Index accounts and load the dictionary if mapping requires account-specific rules (per dependency-r08-r17).  
3. Apply `map_lines` directly to produce `mapped_rows` (per dependency-r08-r06).  
4. Publish once `mapped_rows` is confirmed in `available_outputs`.  

## Retrieved Lessons  
- **dependency-r08-r06**: The sequence `index_accounts → load_dictionary → map_lines → publish` is optimal for `mapped_rows` deliverables, assuming prerequisites are present.  
- **dependency-r08-r08**: Expanding groups (`expand_account`, `expand_period`, `expand_store`) is critical to unlock `source_rows` if they are initially missing.  
- **dependency-r08-r17**: `load_dictionary` must precede `map_lines` to ensure valid account mappings.  

## Execution Checklist  
1. **Verify source_rows availability**:  
   - If `source_rows` is missing, expand the outermost exposed group (e.g., `expand_account`, `expand_store`) to unlock it.  
2. **Prepare mapping prerequisites**:  
   - If `account_index` is missing, run `index_accounts` to link source accounts to supplier records.  
   - If `dictionary_attached` is missing, run `load_dictionary` to attach the account dictionary.  
3. **Apply mapping**:  
   - Run `map_lines` to assign reporting lines to postings (requires `source_rows` and `dictionary_attached`).  
4. **Validate deliverable**:  
   - Confirm `mapped_rows` appears in `available_outputs`.  
5. **Publish**:  
   - Call `publish` to submit the worksheet.  

## Cautions  
- Expansions must be applied to the outermost remaining group to avoid invalid operations.  
- `map_lines` voids the candidate if applied without `source_rows` or `dictionary_attached`.  
- Avoid redundant steps like `aggregate` since `store_totals` is not required here.  
- If `source_rows` remains missing after expansions, the task cannot proceed.  

Current observations and environment feedback always override this skill.