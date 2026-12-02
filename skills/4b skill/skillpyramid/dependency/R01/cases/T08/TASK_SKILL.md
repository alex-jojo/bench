# Ledger Close Aggregate Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare a worksheet for aggregation by loading the account dictionary, mapping source rows to reporting lines, and generating store totals per period, store, and reporting line while preserving year-end adjustment entries.

## Possible Strategies
1. **Load the account dictionary** to ensure mapping logic is available.
2. **Map source rows** to reporting lines using the attached dictionary.
3. **Aggregate** the mapped data by period, store, and reporting line to produce store totals.
4. **Publish** the results once all prerequisites are met.

## Retrieved Lessons
- Use `load_dictionary` to attach the account dictionary before mapping.
- Use `map_lines` to assign reporting lines to source rows.
- Use `aggregate` to generate store totals with proper grouping.
- Avoid reapplying operations with missing prerequisites (e.g., `expand_account` is already expanded).

## Execution Checklist
1. **Check if the account dictionary is attached** (`dictionary_attached`). If not, apply `load_dictionary`.
2. **Map source rows** to reporting lines using `map_lines`.
3. **Aggregate** the mapped rows by period, store, and reporting line using `aggregate`.
4. **Publish** the worksheet once `store_totals` are generated and the deliverable criteria are met.

## Cautions
- Ensure `load_dictionary` is applied before `map_lines` to avoid mapping errors.
- Do not reapply `expand_account` or `expand_period` unless necessary for additional grouping.
- Verify that aggregation does not merge year-end adjustment entries by ensuring proper grouping keys (period, store, reporting line).
- Publish only when `store_totals` are present and the worksheet meets the deliverable format.

Current observations and environment feedback always override this skill.