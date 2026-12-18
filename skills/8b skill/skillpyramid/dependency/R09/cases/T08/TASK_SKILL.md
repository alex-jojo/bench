# Year-End Adjustment Aggregation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store_totals output for year-end adjustments while preserving separate batch entries through group expansion, mapping, and aggregation.

## Possible Strategies
1. Load account dictionary to enable mapping (required for map_lines)
2. Verify required group expansions (period, store, account) are available
3. Map source_rows to reporting lines using expanded groups and dictionary
4. Aggregate mapped rows into store_totals using period/store/reporting line keys
5. Publish final output ensuring adjustment batch entries remain separate

## Retrieved Lessons
- **dependency-r09-r17**: Requires dictionary loading and group expansion before mapping
- **dependency-r09-r07**: Establishes sequence for store totals with expansion prerequisites
- **dependency-r09-r10**: Emphasizes group expansion as prerequisite for mapping logic

## Execution Checklist
1. **Check dictionary attachment**: 
   - If `dictionary_attached` not in available_outputs, execute `load_dictionary`
2. **Verify group expansions**: 
   - Confirm `period_expanded`, `store_expanded`, and `account_expanded` are in available_outputs
3. **Map source rows**: 
   - Execute `map_lines` to assign reporting lines to source_rows using expanded groups
4. **Aggregate totals**: 
   - Apply `aggregate` to produce `store_totals` with grouping by period, store, and reporting line
5. **Final validation**: 
   - Inspect worksheet to confirm adjustment batch entries remain separate
   - Execute `publish` when worksheet meets deliverable requirements

## Cautions
- Ensure group expansions target outermost remaining groups
- Verify mapping does not merge year-end adjustment batch entries
- Confirm aggregation uses correct grouping keys (period, store, reporting line)
- Do not reuse single-use operations like `map_lines` or `aggregate` after success
- Monitor work_units: 4 available for this task

Current observations and environment feedback always override this skill.