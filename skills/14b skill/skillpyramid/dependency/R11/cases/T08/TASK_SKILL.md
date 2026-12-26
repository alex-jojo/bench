# Year-End Adjustment Aggregation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical data aggregation to deliver store_totals with one signed total per period/store/reporting line combination, preserving year-end adjustment entries

## Possible Strategies
1. Expand necessary groups (already present in starting_stock)
2. Index accounts to create account_index (if missing)
3. Map source rows to reporting lines (requires account_index)
4. Aggregate by period/store/reporting line
5. Publish when store_totals meets deliverable requirements

## Retrieved Lessons
- **dependency-r11-r07**: Confirmed sequence index_accounts → map_lines → aggregate → publish for store_totals delivery
- **dependency-r11-r05**: Emphasized mapping after period expansion for reporting-line detail (period_expanded already present)
- **data-materialization-workflow**: General pattern of hierarchical expansion → indexing → mapping → aggregation

## Execution Checklist
1. **Verify prerequisites**:
   - Check if `account_index` is present (use `inspect` if needed)
   - Check if `dictionary_attached` is present (use `load_dictionary` if missing)

2. **Index accounts** (if account_index is missing):
   - Run `index_accounts` to create account_index
   - Consumes 1 work unit, 1 call

3. **Map source rows to reporting lines**:
   - Run `map_lines` to generate mapped_rows
   - Requires account_index as prerequisite
   - Consumes 1 work unit, 1 call

4. **Aggregate by period/store/reporting line**:
   - Run `aggregate` with grouping keys: period, store, reporting line
   - Consumes 1 work unit, 1 call
   - Produces required `store_totals` output

5. **Publish when ready**:
   - Confirm `store_totals` is in available_outputs
   - Run `publish` to submit worksheet
   - Consumes 0 work units, 1 call

## Cautions
- Avoid reusing already-performed operations (check via `inspect`)
- Ensure sufficient work units (minimum 3 required for this sequence)
- Preserve adjustment entries during aggregation (verify grouping keys match deliverable)
- Verify dictionary is attached if account_index requires it
- Do not call `aggregate` before `map_lines` (missing prerequisite)

Current observations and environment feedback always override this skill.