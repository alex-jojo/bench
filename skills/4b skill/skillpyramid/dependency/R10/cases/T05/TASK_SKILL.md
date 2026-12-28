# Assign Reporting Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account to generate the required `mapped_rows` output through sequential tool application.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary to the workbook to enable account indexing.
2. **Index Accounts**: Build a batch index linking source accounts to supplier record keys.
3. **Map Lines**: Assign a reporting line to each original posting using the indexed data.
4. **Publish**: Submit the worksheet when `mapped_rows` is successfully generated.

## Retrieved Lessons
- **Load Dictionary**: Required to enable account indexing for `map_lines`.
- **Index Accounts**: Necessary prerequisite for `map_lines` to function.
- **Map Lines**: Directly produces `mapped_rows` when prerequisites are met.
- **Publication**: Valid only when `mapped_rows` is present and all deliverable criteria are satisfied.

## Execution Checklist
1. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary.  
   - Required for `index_accounts` and `map_lines` to function.  
   - Confirm `dictionary_attached` is generated.  

2. **Index Accounts**: Apply `index_accounts` to create the account index.  
   - Ensures mapping of source accounts to supplier records.  
   - Verify `account_index` is produced.  

3. **Map Lines**: Execute `map_lines` to assign reporting lines to source rows.  
   - Depends on `dictionary_attached` and `account_index`.  
   - Confirm `mapped_rows` is generated.  

4. **Publish**: Use `publish` to submit the worksheet when `mapped_rows` is present.  
   - Valid only after all required outputs (e.g., `store_expanded`, `mapped_rows`) are materialized.  

## Cautions
- **Missing Prerequisites**: If `dictionary_attached` or `account_index` is missing, `map_lines` cannot be applied.  
- **Single-Use Processing**: Once a tool is applied, it cannot be reused. Ensure no irreversible voids occur.  
- **Order Constraints**: `index_accounts` must precede `map_lines` to maintain data integrity.  
- **Environment Feedback**: Always override the skill with current observations (e.g., missing outputs or work unit limits).  

Current observations and environment feedback always override this skill.