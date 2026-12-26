# Map Lines to Mapped Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To assign a reporting line to each original posting in the base worksheet, producing the required `mapped_rows` output for the "Reporting-line detail" task.

## Possible Strategies
1. Expand account and period groups to expose grouping keys.  
2. Load the account dictionary to link accounts to supplier records.  
3. Apply `map_lines` to assign reporting lines to original postings.  
4. Publish when `mapped_rows` is generated and the worksheet meets the deliverable criteria.  

## Retrieved Lessons
- **dependency-r04-r10**: Requires expanding `account` and `period` groups, loading the dictionary, and applying `map_lines` in sequence.  
- **dependency-r04-r05**: Confirms that `dictionary_attached` and `period_expanded` are critical for `map_lines` to produce `mapped_rows`.  
- **dependency-r04-r07**: Highlights that `map_lines` depends on `dictionary_attached` and `mapped_rows` for aggregation.  

## Execution Checklist
1. **Expand account group** (`expand_account`) to expose account details.  
2. **Expand period group** (`expand_period`) to expose period details.  
3. **Load dictionary** (`load_dictionary`) to link accounts to supplier records.  
4. **Apply map_lines** (`map_lines`) to assign reporting lines to original postings.  
5. **Publish** (`publish`) when `mapped_rows` is present and the worksheet meets the deliverable.  

## Cautions
- Ensure no prior processing has already applied `map_lines` (this would void the candidate).  
- Verify that the account dictionary is explicitly included in the starting stock (`load_dictionary` requires it).  
- Check that work units are available for each operation (6 total, with 1 reserved for publication).  
- If `account_expanded` or `period_expanded` are missing, expand them first.  
- Publication is only valid when `mapped_rows` is present and the worksheet satisfies the target deliverable.  

Current observations and environment feedback always override this skill.