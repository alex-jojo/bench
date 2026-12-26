# Map Lines with Prerequisite Validation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Data mapping with prerequisites for deliverables requiring `mapped_rows`, ensuring year-end adjustments are preserved.  

## Possible Strategies  
1. Validate worksheet state using `inspect` to confirm prerequisites.  
2. Expand account groups to generate `source_rows` if missing.  
3. Apply `map_lines` to assign reporting lines to source accounts.  
4. Publish when `mapped_rows` is achieved and year-end adjustments are preserved.  

## Retrieved Lessons  
- **inspect-and-validate-prerequisites**: Validate worksheet state before operations to avoid irreversible failures.  
- **dependency-r10-r10**: `map_lines` requires `source_rows` from `expand_account` for deliverables needing reporting-line assignment.  
- **prerequisite-validation-before-operation-execution**: Ensure dependencies are validated before processing steps.  

## Execution Checklist  
1. **Inspect worksheet state** to confirm available outputs and remaining resources.  
   - Check if `source_rows` is present in `available_outputs`.  
   - Verify `work_units` ≥ 3 (required for `expand_account` and `map_lines`).  
2. **Expand account group** via `expand_account` if `source_rows` is missing.  
   - This generates `source_rows`, a prerequisite for `map_lines`.  
3. **Validate prerequisites** for `map_lines`:  
   - Confirm `source_rows` and `account_index` are available.  
4. **Execute `map_lines`** to produce `mapped_rows`.  
   - This assigns reporting lines to original postings.  
5. **Publish** when `mapped_rows` is present and year-end adjustments are preserved.  

## Cautions  
- Avoid repeating operations already performed by the supplier (e.g., `load_dictionary` or `index_accounts` if already in `starting_stock`).  
- Ensure sufficient work units remain for processing (`work_units` must ≥ 3).  
- Verify year-end adjustment entries are preserved during mapping (do not alter signed amounts or batch separation).  
- Skip `expand_account` if `source_rows` is already available in `starting_stock`.  

Current observations and environment feedback always override this skill.