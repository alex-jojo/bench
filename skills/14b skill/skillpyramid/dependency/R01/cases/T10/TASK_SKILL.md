# Store Close Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Aggregate structured worksheet data into store totals grouped by period, store, and reporting line.

## Possible Strategies
Follow the structured workflow: expand nested groups to unlock source data, map rows to reporting lines using account index, then aggregate by period/store dimensions using dictionary-indexed accounts.

## Retrieved Lessons
- **work-order-processing-abstract**: Structured processing workflow with dependency ordering (expand groups → attach dictionary → map rows → aggregate)
- **dependency-r01-r08**: Account expansion is prerequisite for source data access
- **dependency-r01-r05**: Reporting line mapping requires dictionary attachment and account expansion
- **dependency-r01-r07**: Aggregation requires mapped rows produced by dictionary-indexed mapping

## Execution Checklist
1. **Expand groups**: 
   - Use `expand_account` to unlock source_rows (prerequisite for mapping)
   - Use `expand_period` to expose period groupings
   - Use `expand_store` to expose store groupings
2. **Map source rows**: 
   - Use `map_lines` to assign reporting lines using account_index and dictionary_attached
3. **Aggregate totals**: 
   - Use `aggregate` to produce store_totals grouped by period, store, and reporting line
4. **Publish**: 
   - Use `publish` when store_totals meets deliverable requirements

## Cautions
- Avoid reusing supplier-provided outputs that void candidates (e.g., don't re-expand already expanded groups)
- Verify work_units before aggregation (requires 1 work unit for `aggregate`)
- Ensure all grouping keys (period, store, reporting line) are present in account_index
- Do not publish before store_totals is fully validated
- Confirm no redundant expansions (e.g., if period/store groups are already expanded in starting_stock)

Current observations and environment feedback always override this skill.