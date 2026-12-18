# Generate Signed Store Totals for Year-End Adjustments

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce signed store totals per period and reporting line while preserving year-end adjustment batch entries as separate, unaltered records in the worksheet.

## Possible Strategies
1. Attach account dictionary to enable mapping from source rows to reporting lines
2. Map source rows to reporting lines using dictionary linkage
3. Aggregate mapped rows into store totals by period/store/reporting line
4. Publish final totals while maintaining adjustment batch integrity

## Retrieved Lessons
- **load-dictionary** is prerequisite for all mapping operations
- **map_lines** requires dictionary_attached and source_rows
- **aggregate** produces store_totals from mapped_rows
- **publish** finalizes the worksheet with required deliverables

## Execution Checklist
1. **Inspect** available_outputs to confirm dictionary_attached status
2. If dictionary_attached is missing:
   - Call `load_dictionary` to attach account dictionary
3. Call `map_lines` to produce mapped_rows from source_rows and dictionary
4. Call `aggregate` to generate store_totals from mapped_rows
5. Call `publish` to submit worksheet with store_totals

## Cautions
- Dictionary attachment is mandatory for mapping operations
- Adjustment batch entries must remain in source_rows and are excluded from aggregation
- Work unit limit: 4 calls (dictionary + map + aggregate + publish)
- Cannot reapply operations once executed
- Verify `store_totals` appears in available_outputs before publishing

Current observations and environment feedback always override this skill.