# Year-End Adjustment Aggregation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Aggregate year-end adjustment data into store_totals while preserving separate entries for the year-end adjustment batch, ensuring signed totals per period, store, and reporting line.

## Possible Strategies
1. Load the account dictionary to enable accurate reporting line mapping.
2. Map source rows to reporting lines using existing expanded groups (account_expanded, period_expanded, store_expanded) and the dictionary.
3. Aggregate mapped data by period, store, and reporting line to produce store_totals.
4. Verify that year-end adjustment entries remain unaggregated and publication criteria are met.

## Retrieved Lessons
- **load_dictionary**: Attach the account dictionary to enable mapping (from dependency-r04-r05).
- **map_lines**: Assign reporting lines to postings using expanded groups and the dictionary (from dependency-r04-r10).
- **aggregate**: Generate store_totals by grouping mapped data (from dependency-r04-r07).
- **Preserve adjustments**: Avoid aggregating year-end adjustment entries by ensuring they remain in source_rows (from task_instruction).

## Execution Checklist
1. **Load Dictionary**:
   - Use `load_dictionary` to attach the account dictionary.
   - Verify `dictionary_attached` appears in `available_outputs`.

2. **Map Lines**:
   - Apply `map_lines` using `source_rows`, `account_expanded`, `period_expanded`, and `dictionary_attached`.
   - Confirm `mapped_rows` is generated and available in `available_outputs`.

3. **Aggregate Totals**:
   - Use `aggregate` to produce `store_totals` grouped by period, store, and reporting line.
   - Ensure `store_totals` meets the deliverable criteria (signed totals per grouping).

4. **Publish**:
   - Call `publish` once `store_totals` is confirmed and year-end adjustments are preserved.

## Cautions
- **Prerequisite Checks**: Ensure `dictionary_attached` is loaded before `map_lines`. Missing prerequisites void the workflow.
- **Preserve Adjustments**: Avoid aggregating year-end adjustment entries by ensuring they remain in `source_rows` and are not included in `mapped_rows`.
- **Work Unit Limits**: Monitor remaining work units (4 available) during aggregation; exceeding limits halts processing.
- **Single-Step Reuse**: Do not combine `expand-group` operations with other steps; use atomic group expansions as needed.

Current observations and environment feedback always override this skill.