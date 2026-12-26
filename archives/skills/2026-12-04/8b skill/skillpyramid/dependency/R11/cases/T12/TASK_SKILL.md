# Mapping Lines with Group Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using pre-expanded groups and available dictionary, ensuring year-end adjustments are preserved.

## Possible Strategies
1. Expand missing period and store groups to unlock source data
2. Use pre-attached dictionary and existing account index for mapping
3. Generate mapped_rows through line mapping
4. Publish final worksheet with required deliverable

## Retrieved Lessons
- **expand-group-output**: Use `expand_period` and `expand_store` to materialize missing group outputs
- **dependency-r11-r10**: Period expansion is prerequisite for mapping lines
- **dependency-r11-r17**: Ensure mapped_rows is generated before any aggregation

## Execution Checklist
- Confirm `period_expanded` and `store_expanded` are missing from available_outputs
- Execute `expand_period` to open period group
- Execute `expand_store` to open store group
- Verify `account_index` and `dictionary_attached` are available from starting_stock
- Apply `map_lines` to assign reporting lines to original postings
- Confirm `mapped_rows` appears in available_outputs
- Use `publish` to submit worksheet with deliverable fulfilled

## Cautions
- Expanding groups consumes 1 call/work unit each
- Missing expansions prevent successful mapping
- Preserve batch entries by avoiding aggregation
- Verify all prerequisites before mapping
- No additional operations needed since required outputs are already present