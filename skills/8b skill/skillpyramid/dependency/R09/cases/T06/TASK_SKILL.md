# Deliver Store Totals Per Period

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Automate financial reporting by expanding period groups, mapping source data to reporting lines, and aggregating totals per store, period, and reporting line.

## Possible Strategies
1. Expand period group to enable period-level aggregation
2. Load account dictionary for mapping
3. Map source rows to reporting lines
4. Aggregate mapped data into store_totals output

## Retrieved Lessons
- **dependency-r09-r07**: Group expansion (store/period) must precede mapping and aggregation
- **dependency-r09-r17**: Expand groups before mapping to avoid candidate voids
- **expand-group**: Standardized pattern for expanding store/period/account groups

## Execution Checklist
1. **Check for period_expanded**: Use `inspect` to confirm it's missing from available_outputs
2. **Expand period group**: Apply `expand_period` to produce period_expanded
3. **Load dictionary**: Use `load_dictionary` to attach account dictionary (required for mapping)
4. **Map lines**: Execute `map_lines` to create mapped_rows from source data
5. **Aggregate totals**: Run `aggregate` to generate store_totals using period/store/reporting line grouping
6. **Publish results**: Submit worksheet via `publish` when store_totals is available

## Cautions
- **Order dependency**: Period expansion must precede mapping/aggregation
- **Dictionary requirement**: Load dictionary before mapping to avoid failed mappings
- **Prerequisite validation**: Confirm mapped_rows exists before aggregation
- **Resource limits**: Monitor remaining_calls (8) and work_units (6) to avoid exceeding limits

Current observations and environment feedback always override this skill.