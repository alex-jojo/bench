# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings to generate `mapped_rows` as the required deliverable.

## Possible Strategies
1. Load the account dictionary to enable account indexing.
2. Index source accounts using the dictionary to create `account_index`.
3. Map original postings to reporting lines using `map_lines`.
4. Publish the worksheet once `mapped_rows` is confirmed.

## Retrieved Lessons
- **dependency-r11-r06**: The sequence `load_dictionary → index_accounts → map_lines → publish` is sufficient when `account_expanded` is already available in `starting_stock`.
- **expand-group-output**: Assumes pre-materialized expanded groups (e.g., `account_expanded`) are available, avoiding redundant expansions.
- **dependency-r11-r15**: Prerequisite group expansion (if needed) prevents mapping failures, but this workflow assumes `account_expanded` is already provided.

## Execution Checklist
1. **Load Dictionary**  
   - Action: `load_dictionary`  
   - Check: Confirm `dictionary_attached` appears in `available_outputs`.  
   - Reason: Enables `index_accounts` to link source accounts to supplier keys.  

2. **Index Accounts**  
   - Action: `index_accounts`  
   - Check: Validate `account_index` is generated and added to `available_outputs`.  
   - Reason: Required for `map_lines` to assign reporting lines.  

3. **Map Lines**  
   - Action: `map_lines`  
   - Check: Confirm `mapped_rows` appears in `available_outputs`.  
   - Reason: Directly fulfills the target deliverable of assigning reporting lines.  

4. **Publish**  
   - Action: `publish`  
   - Check: Ensure publication succeeds with no missing prerequisites.  
   - Reason: Finalizes the worksheet with the required `mapped_rows` output.  

## Cautions
- **Missing Dictionary**: If `dictionary_attached` is absent, `index_accounts` will fail, blocking subsequent steps.  
- **Order Sensitivity**: Loading the dictionary and indexing accounts must precede `map_lines` to avoid voiding the candidate.  
- **Pre-Expanded Groups**: Assumes `account_expanded` is already available in `starting_stock`; redundant expansions (e.g., `expand_account`) are unnecessary.  
- **Resource Limits**: Ensure remaining calls and work units suffice for the sequence (4 steps max).  

Current observations and environment feedback always override this skill.