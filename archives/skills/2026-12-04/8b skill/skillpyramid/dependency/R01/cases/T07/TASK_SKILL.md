# Reporting-Line Assignment with Group Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using group expansion and mapping operations to produce the required `mapped_rows` deliverable.

## Possible Strategies
1. Expand the account group to access source rows
2. Load the account dictionary for mapping
3. Assign reporting lines to original postings using `map_lines`
4. Publish the final worksheet with `mapped_rows`

## Retrieved Lessons
- **Group Expansion First**: Expanding the account group (`expand_account`) is required before mapping lines to ensure source rows are accessible (from dependency-r01-r17).
- **Dictionary Dependency**: The `load_dictionary` step must precede `map_lines` to enable account translation (from dependency-r01-r05).
- **Work Unit Management**: The workflow consumes 4 work units (expand_account, load_dictionary, map_lines, publish) within the allocated 4 units.

## Execution Checklist
1. **Expand Account Group**: Use `expand_account` to generate `account_expanded` (required for source rows).  
   - Check: `account_expanded` not in `available_outputs`  
   - Action: `expand_account`  

2. **Load Dictionary**: Attach the account dictionary using `load_dictionary` to enable mapping.  
   - Check: `dictionary_attached` not in `available_outputs`  
   - Action: `load_dictionary`  

3. **Map Lines**: Assign reporting lines to original postings with `map_lines`.  
   - Check: `mapped_rows` not in `available_outputs` and `source_rows` accessible  
   - Action: `map_lines`  

4. **Publish**: Submit the worksheet with `publish` once `mapped_rows` is available.  
   - Check: `mapped_rows` in `available_outputs`  
   - Action: `publish`  

## Cautions
- **Work Unit Limit**: The workflow uses all 4 work units; no retries allowed.  
- **Prerequisite Order**: `expand_account` must precede `load_dictionary` to avoid missing source rows.  
- **No Redundancy**: Skip steps if outputs are already present in `available_outputs`.  
- **Call Count**: This sequence uses 4 calls (expand_account, load_dictionary, map_lines, publish) within the 6 available calls.  

Current observations and environment feedback always override this skill.