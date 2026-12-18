# Map Reporting Lines from Base Worksheet

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process base worksheet through dictionary loading, account expansion, indexing, and mapping to produce required mapped_rows output

## Possible Strategies
1. Load account dictionary (dictionary_attached) 
2. Expand account group (account_expanded) 
3. Build account index (account_index) 
4. Map original postings to reporting lines (mapped_rows) 
5. Publish final worksheet

## Retrieved Lessons
- Use `load_dictionary` first to attach account dictionary (required for mapping)
- Reuse `expand-group-and-publish` for atomic account expansion
- Ensure `account_index` is available before invoking `map_lines`
- Verify all prerequisites exist via `inspect` before critical operations

## Execution Checklist
1. **Load Dictionary**  
   - Action: `load_dictionary`  
   - Check: Confirm `dictionary_attached` appears in `available_outputs`  

2. **Expand Account Group**  
   - Action: `expand_account`  
   - Check: Verify `account_expanded` is available via `inspect`  

3. **Index Accounts**  
   - Action: `index_accounts`  
   - Check: Ensure `account_index` appears in `available_outputs`  

4. **Map Lines**  
   - Action: `map_lines`  
   - Check: Confirm `mapped_rows` is generated before proceeding  

5. **Publish**  
   - Action: `publish`  
   - Check: Validate `mapped_rows` exists in `available_outputs`  

## Cautions
- Missing prerequisites (dictionary, expansion, index) will void processing
- `publish` ends the order immediately - no retries allowed
- Work units and calls are limited - optimize step order to avoid waste
- If any step fails, the entire workflow is invalidated
- Always verify outputs via `inspect` before critical operations