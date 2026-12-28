# Use Map Lines to Generate Mapped Rows

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using the existing account_index, ensuring year-end adjustment batch entries are preserved and mapped_rows is generated for publication.

## Possible Strategies
1. Confirm `account_index` is available in `available_outputs` (already provided in starting_stock).  
2. Apply `map_lines` to directly produce `mapped_rows` as the required output.  
3. Verify `mapped_rows` meets the deliverable criteria before publishing.  

## Retrieved Lessons
- **use-specific-tool-for-required-output**: Apply `map_lines` directly to generate `mapped_rows` when `account_index` is available.  
- **dependency-r11-r17**: `map_lines` must follow `index_accounts` (already satisfied via starting_stock).  

## Execution Checklist
1. **Inspect** the worksheet to confirm `account_index` is present in `available_outputs` (already true from starting_stock).  
2. **Apply `map_lines`** to assign reporting lines to source accounts, preserving year-end adjustments.  
3. **Inspect** again to verify `mapped_rows` is now in `available_outputs`.  
4. **Publish** the worksheet once `mapped_rows` is confirmed, as it satisfies the deliverable.  

## Cautions
- Avoid reapplying `map_lines` if `account_index` has already been processed.  
- Ensure year-end adjustment entries are not altered during mapping.  
- Do not use `aggregate` or `expand_store` as they are irrelevant to generating `mapped_rows`.  

Current observations and environment feedback always override this skill.