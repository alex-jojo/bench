# Store Close Aggregation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate worksheet_aggregation outputs (store_totals) by expanding nested groups, mapping transactions to reporting lines, and aggregating by period/store/line using pre-indexed accounts.

## Possible Strategies
Follow the dependency-validated sequence: 
1. Expand period/store groups to unlock source data
2. Map source rows to reporting lines using pre-indexed accounts
3. Aggregate by period, store, and reporting line
4. Publish final output when store_totals is complete

## Retrieved Lessons
- **dependency-r06-r07**: Confirmed that index → map → aggregate → publish sequence works when prerequisites are met
- **dependency-r06-r10**: Validated that expanding period/store first enables mapping with pre-indexed accounts
- **data-preparation-output-workflow**: Emphasized dependency management and resource constraints for worksheet processing

## Execution Checklist
1. **Expand Period Group**: Use `expand_period` to unlock period-specific data (costs 1 work unit)
2. **Expand Store Group**: Use `expand_store` to generate source_rows (costs 1 work unit)
3. **Map Lines**: Apply `map_lines` to assign reporting lines to source_rows (costs 1 work unit)
4. **Aggregate**: Run `aggregate` with grouping keys (period, store, reporting line) to produce store_totals (costs 1 work unit)
5. **Publish**: Submit via `publish` when store_totals is present in available_outputs (costs 0 work units)

## Cautions
- Expansions must be done in outermost-first order (period then store)
- Map_lines requires source_rows which may require store/period expansion
- Aggregate consumes work_units and must be performed last
- Verify available_outputs after each step to avoid redundant operations
- If work_units drop below 4, skip non-critical expansions to preserve resources

Current observations and environment feedback always override this skill.