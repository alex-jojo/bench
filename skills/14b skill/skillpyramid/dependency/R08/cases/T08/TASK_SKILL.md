# Year-End Adjustment Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate worksheet-aggregation outputs with one signed total per period/store/reporting line combination, preserving adjustment batch entries through careful sequencing.

## Possible Strategies
1. Verify source_rows are available and unmapped
2. Load dictionary if missing, then map source rows to reporting lines
3. Aggregate by period/store/reporting line
4. Validate totals preserve adjustment batch entries
5. Publish when store_totals meets delivery criteria

## Retrieved Lessons
- **dependency-r08-r10** confirms that expanding account/store groups, loading the dictionary, and mapping lines achieves the goal efficiently
- **data-preparation-workflow** establishes the need to validate prerequisites before core processing
- **dependency-r08-r08** shows that group expansions enable source_rows, which are already present in this case

## Execution Checklist
1. **Verify source_rows availability**: Confirm source_rows are in starting_stock (already present)
2. **Check dictionary_attachment**: If dictionary_attached is missing, run `load_dictionary` (required for map_lines)
3. **Map source rows**: Execute `map_lines` to assign reporting lines (requires source_rows and dictionary_attached)
4. **Aggregate totals**: Apply `aggregate` with grouping keys: period, store, reporting line
5. **Validate adjustment preservation**: Ensure store_totals includes separate entries with equal signed amounts from the adjustment batch
6. **Publish when ready**: Confirm store_totals is in available_outputs before calling `publish`

## Cautions
- Avoid reusing already-performed expansions (check starting_stock first)
- Ensure work_units ≥ 4 before aggregation (current resources: 4 units available)
- Verify adjustment batch entries are not inadvertently merged during aggregation
- Respect remaining_calls limit (max 6 total operations)
- If dictionary_attachment fails, the mapping step will void the candidate

Current observations and environment feedback always override this skill.