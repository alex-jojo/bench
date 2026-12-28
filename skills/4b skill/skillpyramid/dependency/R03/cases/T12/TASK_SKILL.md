# Map Lines for Reporting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts while preserving year-end adjustment batch entries through the `map_lines` tool, ensuring deliverable compliance with the required output `mapped_rows`.

## Possible Strategies
1. **Verify prerequisites**: Confirm `account_index` and `dictionary_attached` are available (already present in starting stock).  
2. **Apply `map_lines`**: Use the `map_lines` tool to generate `mapped_rows` by linking source accounts to reporting lines.  
3. **Publish**: Submit the worksheet for delivery once `mapped_rows` is complete, ensuring year-end adjustments remain unaltered.  

## Retrieved Lessons
- **tool-driven-output-generation**: Sequence tools (`map_lines`) to generate required outputs (`mapped_rows`) while respecting dependencies.  
- **dependency-r03-r06**: `map_lines` requires `account_index` and `dictionary_attached` for accurate reporting line assignment.  
- **dependency-r03-r09**: Load the dictionary (`load_dictionary`) when `base_worksheet` and `store_expanded` are available to enable valid mappings.  

## Execution Checklist
1. **Inspect worksheet**: Confirm `account_index` and `dictionary_attached` are present (already available from starting stock).  
2. **Apply `map_lines`**: Execute the `map_lines` tool to generate `mapped_rows`, ensuring year-end adjustment entries are preserved.  
3. **Publish**: Use `publish` to submit the worksheet when `mapped_rows` is complete and no irreparable failures occurred.  

## Cautions
- **Avoid reapplying `map_lines`**: Once executed, reusing it voids the candidate and ends the order.  
- **Manage work units**: Each tool use consumes one work unit; ensure sufficient resources (3 work units) are available.  
- **Preserve batch entries**: Do not merge or alter year-end adjustment entries during mapping.  
- **Check for missing outputs**: If `source_rows` is required (as in some trajectories), explicitly verify its presence before publishing.  

Current observations and environment feedback always override this skill.