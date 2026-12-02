# Assign Reporting Lines to Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings to generate `mapped_rows` as the required deliverable.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary using `load_dictionary` to enable mapping of reporting lines.
2. **Map Lines**: Execute `map_lines` to assign reporting lines to source accounts after dictionary attachment.
3. **Publish**: Submit the worksheet for delivery once `mapped_rows` is generated.

## Retrieved Lessons
- **load_dictionary** must precede **map_lines** to ensure the account dictionary is attached.
- **map_lines** directly produces `mapped_rows`, the required output.
- **publish** is triggered once all prerequisites (dictionary_attached, source_rows) are met.

## Execution Checklist
1. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary.  
   - Required: No prerequisites (dictionary_attached is missing initially).  
   - Output: `dictionary_attached`.  

2. **Map Lines**: Execute `map_lines` to assign reporting lines to source rows.  
   - Required: `dictionary_attached` and `source_rows` (available in starting stock).  
   - Output: `mapped_rows`.  

3. **Publish**: Use `publish` to submit the worksheet once `mapped_rows` is generated.  
   - Required: `mapped_rows` and no missing prerequisites.  
   - Output: Completion of the work order.  

## Cautions
- Avoid reapplying `load_dictionary` or `map_lines` if already executed.  
- Ensure `dictionary_attached` is present before calling `map_lines`.  
- No need to expand accounts or stores since `account_expanded` and `store_expanded` are already in starting stock.  
- Use `inspect` to verify intermediate outputs (e.g., `dictionary_attached`, `mapped_rows`) if needed, but it does not consume work units.  

Current observations and environment feedback always override this skill.