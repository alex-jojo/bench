# Year-End Adjustment Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structured data aggregation for financial worksheets requiring store-period-reporting-line totals with preservation of year-end adjustment entries

## Possible Strategies
Process source_rows through mapping to reporting lines, then aggregate by period/store/line while maintaining batch-specific entries. Leverage pre-expanded groups and existing starting_stock to minimize operations.

## Retrieved Lessons
- **dependency-r12-r07** confirms that when pre-expanded groups are available, the optimal sequence is: load_dictionary → map_lines → aggregate → publish
- **structured-data-processing-workflow** emphasizes prerequisite validation and tool sequencing
- **dependency-r12-r20** establishes that expanding store/period groups is critical for source_rows, though not required here as they're already in starting_stock

## Execution Checklist
1. **Validate prerequisites**: Use `inspect` to confirm availability of source_rows, account_expanded, period_expanded, store_expanded
2. **Build account index**: If account_index is missing, execute `index_accounts` (consumes 1 work unit)
3. **Attach dictionary**: Execute `load_dictionary` (consumes 1 work unit)
4. **Map source rows**: Execute `map_lines` to assign reporting lines (consumes 1 work unit)
5. **Aggregate totals**: Execute `aggregate` with grouping keys (period, store, reporting line) (consumes 1 work unit)
6. **Publish output**: Confirm store_totals is available and execute `publish`

## Cautions
- Avoid reusing already-performed operations (check via `inspect`)
- Ensure work_units ≥ 4 before initiating aggregation (4 units exactly needed for this sequence)
- Maintain separate entries for year-end adjustments during mapping
- Verify all grouping keys (period, store, reporting line) are present in aggregation
- Do not re-expand groups already in starting_stock (account_expanded, period_expanded, store_expanded)

Current observations and environment feedback always override this skill.