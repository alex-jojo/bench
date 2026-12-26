# Store Close Schedule Automation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial-worksheet-aggregation to produce store_totals by validating prerequisites, expanding groups, mapping lines, and aggregating data while minimizing resource usage.

## Possible Strategies
1. Validate dictionary attachment prerequisite
2. Expand account/store groups if needed to unlock source data
3. Map source rows to reporting lines
4. Aggregate by period/store/reporting line
5. Publish when store_totals is complete

## Retrieved Lessons
- **group-expansion-and-prerequisite-validation**: Ensures dictionary_attachment is present before unlocking source data (required for map_lines)
- **dependency-r08-r08**: Highlights that period/account/store expansion is prerequisite for source data access
- **dependency-r08-r17**: Emphasizes mapping as required pre-aggregation step
- **dependency-r08-r05**: Confirms map_lines requires dictionary load and store expansion

## Execution Checklist
1. **Inspect** worksheet to identify missing prerequisites (e.g., `dictionary_attached`, `source_rows`)
2. **Load dictionary** via `load_dictionary` if `dictionary_attached` is missing
3. **Expand account** (`expand_account`) and **store** (`expand_store`) groups to unlock `source_rows`
4. **Map lines** via `map_lines` to generate `mapped_rows` (requires `source_rows` and `dictionary_attached`)
5. **Aggregate** via `aggregate` to produce `store_totals` (grouping keys: period, store, reporting line)
6. **Publish** worksheet when `store_totals` is available

## Cautions
- Single-use processing operations must be carefully ordered to avoid voiding the candidate
- Work unit budget (6 units) requires precise operation sequencing
- Period_expanded is already in starting_stock but must be validated as unlocked
- Avoid redundant expansions (e.g., `expand_period` is not needed if `period_expanded` is already present)
- Publication must occur only after `store_totals` is fully materialized

Current observations and environment feedback always override this skill.