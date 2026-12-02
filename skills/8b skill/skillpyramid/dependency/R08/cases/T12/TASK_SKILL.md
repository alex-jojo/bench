# Report-Line Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings while preserving year-end adjustment batch entries. This workflow ensures mapped_rows is generated and published when all prerequisites are met.

## Possible Strategies
1. Expand required groups (store) to unlock source_rows
2. Use existing account_index and dictionary_attached for mapping
3. Apply map_lines to generate mapped_rows
4. Publish when mapped_rows is complete

## Retrieved Lessons
- **Dictionary Precedence**: Load dictionary before expansion (already in starting_stock)
- **Group Expansion**: Expand store group to unlock source_rows (initially missing)
- **Mapping Dependency**: Requires account_index (available) and source_rows (missing)
- **Preservation Rule**: Maintain batch entries during mapping

## Execution Checklist
1. **Verify Dictionary**: Confirm `dictionary_attached` is in `available_outputs` (already present)
2. **Expand Store Group**: 
   - Use `expand_store` to produce `store_expanded` (initially missing)
   - Check `store_expanded` appears in `available_outputs` after expansion
3. **Confirm Source Rows**: 
   - Verify `source_rows` become available after store expansion
4. **Map Lines**: 
   - Execute `map_lines` with `account_index` and `source_rows` to produce `mapped_rows`
5. **Publish**: 
   - Submit worksheet using `publish` when `mapped_rows` is generated
   - Ensure work units (3 remaining) and calls (5 remaining) are sufficient

## Cautions
- **Group Validity**: Ensure `store` is the outermost remaining group before expansion
- **No Redundancy**: Skip expansion if `store_expanded` is already present
- **Resource Limits**: Monitor work units (3 available) for expansion/mapping operations
- **Batch Preservation**: Avoid aggregation tools that might alter year-end adjustments

Current observations and environment feedback always override this skill.