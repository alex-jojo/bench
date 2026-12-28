# Map Lines to Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using the `map_lines` tool when source_rows are available in the worksheet.

## Possible Strategies
1. **Expand Store Group**: Use `expand_store` to generate `store_expanded`, which may unlock `source_rows` for mapping.
2. **Load Dictionary**: Apply `load_dictionary` to attach the account dictionary, as it is required for `map_lines` to function.
3. **Map Lines**: Use `map_lines` to assign reporting lines to source accounts once `source_rows` and the dictionary are available.
4. **Publish**: Submit the worksheet for delivery once `mapped_rows` is produced.

## Retrieved Lessons
- **dependency-r05-r06**: `index_accounts`, `load_dictionary`, and `map_lines` in sequence reliably produce `mapped_rows` for the "Reporting-line detail" task.
- **dependency-r05-r08**: Expanding account, period, and store groups is sufficient to meet deliverable requirements when starting stock includes `base_worksheet` and `account_expanded`.
- **dependency-r05-r01**: `expand_account` alone can trigger publication if `account_expanded` is present, but this task requires `mapped_rows`.

## Execution Checklist
1. **Expand Store Group**  
   - Use `expand_store` to generate `store_expanded` (required to unlock `source_rows` for mapping).  
   - **Check**: Ensure `store_expanded` is available before proceeding.  

2. **Load Dictionary**  
   - Apply `load_dictionary` to attach the account dictionary.  
   - **Check**: Confirm `dictionary_attached` is produced.  

3. **Map Lines**  
   - Use `map_lines` to assign reporting lines to source accounts.  
   - **Check**: Verify `mapped_rows` is generated.  

4. **Publish**  
   - Submit the worksheet for delivery using `publish` once `mapped_rows` is present.  
   - **Check**: Ensure `mapped_rows` meets the deliverable criteria.  

## Cautions
- **Source Rows Dependency**: If `source_rows` are missing, expanding the store group (`expand_store`) is critical to unlock them.  
- **Dictionary Requirement**: `load_dictionary` must be applied first; skipping it invalidates `map_lines`.  
- **Single-Use Processing**: Reapplying tools like `expand_store` after use is invalid.  
- **Minimal Calls**: Prioritize necessary steps (e.g., `expand_store`, `load_dictionary`, `map_lines`) to minimize calls.  

Current observations and environment feedback always override this skill.