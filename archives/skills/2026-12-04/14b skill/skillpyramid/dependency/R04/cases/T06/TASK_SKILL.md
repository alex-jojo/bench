# Generate Store Totals with Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver store totals (`store_totals`) by expanding missing group keys (account, period), loading the account dictionary, mapping postings to reporting lines, and aggregating by period/store/reporting line.

## Possible Strategies
1. Expand missing account and period groups to materialize prerequisites.
2. Load the account dictionary for mapping validation.
3. Map source postings to reporting lines.
4. Aggregate mapped rows into store totals.
5. Publish when all deliverable requirements are met.

## Retrieved Lessons
- **expand-group-for-output-materialization**: Use `expand_account` and `expand_period` to generate missing group-expanded outputs (`account_expanded`, `period_expanded`) before mapping.
- **dependency-r04-r20**: Group expansion and mapping are required for reporting line totals; ensure `dictionary_attached` is available before `map_lines`.
- **dependency-r04-r07**: Confirm `account_expanded` and `period_expanded` are present before proceeding to mapping and aggregation.

## Execution Checklist
1. **Verify starting_stock**: Confirm `base_worksheet` and `store_expanded` are present.
2. **Expand missing groups**:
   - If `account_expanded` is missing, apply `expand_account`.
   - If `period_expanded` is missing, apply `expand_period`.
3. **Load dictionary**: Apply `load_dictionary` to attach reference data for mapping.
4. **Map postings**: Apply `map_lines` to assign reporting lines, producing `mapped_rows`.
5. **Aggregate totals**: Apply `aggregate` on `mapped_rows` to generate `store_totals`.
6. **Publish**: Confirm `store_totals` is in `available_outputs` and execute `publish`.

## Cautions
- Avoid re-expanding already expanded groups (e.g., `store_expanded` is already in starting_stock).
- Ensure `dictionary_attached` is present before `map_lines`; missing dictionary data will invalidate mapping.
- Work units (6) must cover all steps; avoid redundant operations.
- If `source_rows` are missing, verify whether `store_expanded` has been fully processed to unlock them.
- Publication fails if `store_totals` is incomplete or if prerequisites like `mapped_rows` are missing.

Current observations and environment feedback always override this skill.