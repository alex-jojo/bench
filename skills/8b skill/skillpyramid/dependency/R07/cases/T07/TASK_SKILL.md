# Reporting-Line Assignment for Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings and deliver the mapped_rows output, ensuring all required processing steps are completed.

## Possible Strategies
1. Expand the store group to unlock source_rows (initially missing in starting_stock).
2. Load the account dictionary to enable mapping via `map_lines`.
3. Build the account index to link source accounts to supplier records.
4. Map lines to assign reporting details to each original posting.
5. Publish the worksheet once mapped_rows is generated.

## Retrieved Lessons
- **Expand store groups first**: `expand_store` unlocks `source_rows` (initially missing), as observed in trajectory R20. This ensures access to source data before mapping.
- **Dictionary attachment is mandatory**: `load_dictionary` must precede `index_accounts` (as seen in dependency-r07-r06), or the candidate is voided.
- **Index before mapping**: `index_accounts` must complete before `map_lines` (dependency-r07-r06), as missing prerequisites void the workflow.
- **Avoid aggregation**: Aggregation (`aggregate`) is not required for `mapped_rows` deliverables, as confirmed by trajectory R20's failed publication with `store_totals`.

## Execution Checklist
1. **Expand Store Group**:  
   - Use `expand_store` to unlock `source_rows` (initially missing).  
   - **Check**: Confirm `store_expanded` is available in `available_outputs`.

2. **Load Account Dictionary**:  
   - Use `load_dictionary` to attach the dictionary.  
   - **Check**: Verify `dictionary_attached` appears in `available_outputs`.

3. **Index Accounts**:  
   - Use `index_accounts` to build the batch index.  
   - **Check**: Ensure `account_index` is generated and available.

4. **Map Lines to Postings**:  
   - Use `map_lines` to assign reporting lines to source accounts.  
   - **Check**: Confirm `mapped_rows` is produced and matches the target deliverable.

5. **Publish Results**:  
   - Use `publish` to submit the worksheet once `mapped_rows` is complete.  
   - **Check**: Ensure no prerequisites (e.g., missing `account_index`) prevent publication.

## Cautions
- **Order dependency**: Skipping `expand_store` or `load_dictionary` voids the candidate.  
- **Prerequisite validation**: Always inspect `available_outputs` before each step to avoid redundant calls.  
- **Work unit limits**: Use 4 work units efficiently—each step consumes 1 call.  
- **Avoid aggregation**: Do not use `aggregate` unless totals are explicitly required (not in this task).  

Current observations and environment feedback always override this skill.