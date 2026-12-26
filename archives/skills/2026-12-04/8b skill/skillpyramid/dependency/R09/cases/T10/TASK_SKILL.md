# Deliver Store Totals Per Period and Reporting Line

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver signed store totals grouped by period and reporting line using group expansion, mapping, and aggregation.

## Possible Strategies
1. Expand required groups (store, period, account) using `expand-group` skill
2. Map source rows to reporting lines using `map_lines` with dictionary
3. Aggregate mapped data to produce `store_totals` by period/store/reporting line
4. Publish final output when all prerequisites are met

## Retrieved Lessons
- Use `expand-group` for atomic group expansion (store, period, account)
- Map lines requires dictionary attachment and group expansions
- Aggregation needs mapped rows and grouping keys
- Always verify output existence via `inspect` before processing

## Execution Checklist
1. **Check for missing group expansions**:
   - Use `inspect` to confirm `store_expanded`, `period_expanded`, and `account_expanded` are missing
   - For each missing group:
     - Apply `expand_store`/`expand_period`/`expand_account` to generate expanded group output

2. **Verify dictionary attachment**:
   - Confirm `dictionary_attached` is present from starting stock
   - If missing, use `load_dictionary` to attach dictionary

3. **Map source rows to reporting lines**:
   - Use `map_lines` with `account_index` and expanded groups
   - Confirm `mapped_rows` is generated

4. **Aggregate to store totals**:
   - Apply `aggregate` to produce `store_totals` grouped by period, store, and reporting line
   - Ensure all required grouping keys are available

5. **Final validation and submission**:
   - Use `inspect` to confirm `store_totals` is present
   - Call `publish` to submit deliverable

## Cautions
- Do not proceed with mapping without complete group expansions
- Aggregation fails if `mapped_rows` is missing
- Ensure all required outputs (store_expanded, period_expanded, account_expanded) are present before mapping
- Publication only succeeds with valid `store_totals` output
- Watch work unit limits (5 units available for processing)
- Avoid redundant operations - if a group is already expanded, skip expansion step

Current observations and environment feedback always override this skill.