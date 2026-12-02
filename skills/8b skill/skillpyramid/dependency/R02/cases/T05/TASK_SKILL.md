# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `mapped_rows` by attaching the account dictionary, indexing accounts, expanding the account group, and mapping original postings to reporting lines.

## Possible Strategies
1. Load the account dictionary (`load_dictionary`) to enable account mapping.
2. Build an account index (`index_accounts`) linking source accounts to supplier records.
3. Expand the account group (`expand_account`) to unlock detailed account data.
4. Map reporting lines to source rows using `map_lines`.
5. Publish the final output once `mapped_rows` is generated.

## Retrieved Lessons
- **Dictionary Attachment**: `load_dictionary` must precede `index_accounts` to establish the account mapping framework.
- **Indexing Before Mapping**: `index_accounts` is required to generate `account_index`, which is a prerequisite for `map_lines`.
- **Single Group Expansion**: Only account expansion is needed, avoiding unnecessary period/store expansions.

## Execution Checklist
1. **Check Dictionary Attachment**:  
   - If `dictionary_attached` is not available, call `load_dictionary`.  
   - Verify `dictionary_attached` is present in available_outputs.

2. **Build Account Index**:  
   - If `account_index` is missing, call `index_accounts`.  
   - Confirm `account_index` is generated and available.

3. **Expand Account Group**:  
   - Call `expand_account` to produce `account_expanded`.  
   - Verify `account_expanded` is present in available_outputs.

4. **Map Reporting Lines**:  
   - Call `map_lines` to assign reporting lines to source rows.  
   - Confirm `mapped_rows` is generated and available.

5. **Publish Deliverable**:  
   - Call `publish` to submit the worksheet with `mapped_rows` as the final output.  
   - Ensure no prerequisites are missing and work units are sufficient.

## Cautions
- **Prerequisite Dependency**: Missing `dictionary_attached` or `account_index` voids the candidate.  
- **No Period/Store Expansion**: This workflow excludes period/store expansions to avoid unnecessary steps.  
- **Irreversible Failure**: Any failed step (e.g., missing `dictionary_attached`) ends the task immediately.  
- **Work Unit Limits**: Ensure sufficient work units (5 available) for all steps.  

Current observations and environment feedback always override this skill.