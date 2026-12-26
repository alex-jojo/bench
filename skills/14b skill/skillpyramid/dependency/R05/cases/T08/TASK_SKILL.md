# Year-End Adjustment Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial-aggregation task to deliver store_totals with one signed total per period, store, and reporting line combination, preserving year-end adjustment entries.

## Possible Strategies
Follow the validated sequence from dependency-r05-r07: load_dictionary → map_lines → aggregate → publish. This path ensures minimal calls while meeting deliverable requirements.

## Retrieved Lessons
- **dependency-r05-r07**: Confirmed that load_dictionary → map_lines → aggregate → publish completes the deliverable with minimal calls when starting stock includes source_rows and expanded groups.
- **group-expansion-key-materialization**: Confirmed that account_expanded, period_expanded, and store_expanded are already in starting_stock, eliminating need for redundant expansion.
- **dependency-r05-r11**: Confirmed that period_expanded is already available in starting_stock, avoiding outermost-group expansion dependencies.

## Execution Checklist
1. **Verify prerequisites**: Confirm starting_stock contains source_rows, account_expanded, period_expanded, store_expanded.
2. **Load dictionary**: Apply `load_dictionary` to attach the account dictionary (required for reporting line mapping).
3. **Map source rows**: Apply `map_lines` to assign reporting lines to source_rows (produces mapped_rows).
4. **Aggregate results**: Apply `aggregate` to generate store_totals by period, store, and reporting line.
5. **Publish**: Submit via `publish` when store_totals meets deliverable requirements.

## Cautions
- Ensure work_units ≥ 3 (load_dictionary, map_lines, aggregate each consume 1 work unit).
- Avoid reusing `expand_*` tools as groups are already expanded in starting_stock.
- Verify preservation of year-end adjustment entries during aggregation (no filtering or modification steps should occur).
- If `dictionary_attached` is missing, `map_lines` will fail irreversibly.

Current observations and environment feedback always override this skill.