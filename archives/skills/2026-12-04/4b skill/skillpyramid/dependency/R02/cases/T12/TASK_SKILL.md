# Ledger Close Mapping Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform financial data mapping by assigning reporting lines to source accounts while preserving year-end adjustment entries, leveraging pre-existing indexes and dictionaries.

## Possible Strategies
1. **Validate prerequisites**: Confirm `account_index` and `dictionary_attached` are available (already in starting_stock).  
2. **Execute mapping**: Use `map_lines` to assign reporting lines to source accounts.  
3. **Preserve adjustments**: Ensure year-end adjustment entries remain unaltered during mapping.  
4. **Publish results**: Submit the worksheet once `mapped_rows` is generated and validated.  

## Retrieved Lessons
- **Tool sequencing**: Use `map_lines` after `index_accounts` and `load_dictionary` (already satisfied by starting_stock).  
- **Preservation requirement**: Explicitly avoid modifying year-end adjustment entries (handled by pre-existing `account_index`).  
- **Publication criteria**: Confirm `mapped_rows` is generated and matches the target deliverable.  

## Execution Checklist
1. **Check prerequisites**:  
   - `account_index` is available (from starting_stock).  
   - `dictionary_attached` is available (from starting_stock).  
2. **Apply mapping**:  
   - Use `map_lines` to generate `mapped_rows`.  
3. **Validate output**:  
   - Ensure `mapped_rows` contains original postings with reporting lines.  
   - Verify year-end adjustment entries are preserved (no changes to signed amounts).  
4. **Publish**:  
   - Call `publish` when `mapped_rows` meets the target criteria.  

## Cautions
- **Do not re-expand groups**: `expand_period` and `expand_store` are already in starting_stock and unnecessary for this task.  
- **Avoid overwriting**: Ensure `map_lines` does not alter year-end adjustment entries.  
- **Single-use tools**: Once `map_lines` is applied, it cannot be reapplied.  
- **Publication dependency**: `mapped_rows` must be explicitly generated before `publish` is called.  

Current observations and environment feedback always override this skill.