# Ledger Close Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Orchestrate worksheet processing to generate store_totals by expanding necessary groups, mapping reporting lines, and aggregating totals while respecting resource constraints.

## Possible Strategies
1. Expand period group to materialize period_expanded
2. Load account dictionary and index accounts
3. Map source rows to reporting lines
4. Aggregate totals by period/store
5. Validate outputs before publication

## Retrieved Lessons
- Use `expand_period` to generate required period_expanded output (dependency-r11-r03)
- `load_dictionary → index_accounts → map_lines` sequence produces valid mapped_rows (dependency-r11-r06)
- `aggregate` produces store_totals when grouped by period/store (group-expansion-and-publication)
- Publication requires all required outputs to be present (dependency-r11-r18)

## Execution Checklist
1. **Check dictionary status**: If `dictionary_attached` is missing, execute `load_dictionary`
2. **Index accounts**: Execute `index_accounts` if `account_index` is missing
3. **Expand period**: Execute `expand_period` to generate `period_expanded`
4. **Map lines**: Execute `map_lines` to assign reporting lines
5. **Aggregate totals**: Execute `aggregate` to produce `store_totals`
6. **Validate outputs**: Use `inspect` to confirm all required outputs are present
7. **Publish**: Execute `publish` when worksheet meets deliverable criteria

## Cautions
- Avoid reapplying already performed operations (e.g., re-expanding already expanded groups)
- Ensure prerequisite outputs exist before aggregation (e.g., `period_expanded` must be present)
- Monitor work unit usage to avoid exceeding resource limits
- If `store_totals` is already present, skip aggregation
- If publication fails, recheck all required outputs and prerequisites

Current observations and environment feedback always override this skill.