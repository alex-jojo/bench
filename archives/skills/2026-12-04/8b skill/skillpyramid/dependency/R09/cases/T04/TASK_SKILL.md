# Deliver Store Totals via Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store_totals output by expanding period/store groups, mapping reporting lines, and aggregating data using grouping keys.

## Possible Strategies
1. Expand period and store groups using `expand-group` for required outputs
2. Load account dictionary to enable mapping
3. Map source data to reporting lines
4. Aggregate mapped data into store_totals
5. Publish final deliverable

## Retrieved Lessons
- Use `expand-group` with "period" parameter to produce `period_expanded` (from expand-period-via-expand-group)
- Use `expand-group` with "store" parameter to produce `store_expanded` (from dependency-r09-r01)
- Load dictionary before mapping lines (from dependency-r09-r07)
- Map lines to create `mapped_rows` prerequisite for aggregation
- Aggregate using `aggregate` tool to produce `store_totals`

## Execution Checklist
1. **Check for missing groups**: Use `inspect` to confirm `period_expanded` and `store_expanded` are missing
2. **Expand period group**: Apply `expand-group` with "period" parameter to create `period_expanded`
3. **Expand store group**: Apply `expand-group` with "store" parameter to create `store_expanded`
4. **Load dictionary**: Use `load_dictionary` to attach account dictionary
5. **Map lines**: Execute `map_lines` to produce `mapped_rows`
6. **Aggregate totals**: Run `aggregate` to generate `store_totals` by period/store/reporting line
7. **Publish results**: Use `publish` when worksheet contains `store_totals`

## Cautions
- Requires both period and store expansions before mapping
- Missing `dictionary_attached` will prevent `map_lines`
- Premature aggregation without `mapped_rows` voids the candidate
- Only valid when `store_totals` is the required output
- Ensure all group expansions are complete before aggregation
Current observations and environment feedback always override this skill.