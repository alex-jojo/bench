# Aggregate and Publish for Period, Store, and Reporting Line Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` by aggregating data per period, store, and reporting line while preserving the year-end adjustment batch's separate entries.

## Possible Strategies
1. **Apply `aggregate`** with grouping keys: period, store, and reporting line to produce `store_totals`.
2. **Preserve `source_rows`** by avoiding operations that overwrite them (e.g., `map_lines`).
3. **Publish** when `store_totals` is generated and meets the deliverable criteria.

## Retrieved Lessons
- **`aggregate`** produces `store_totals` by grouping data, which is the required output.
- **Preserve `source_rows`** to maintain year-end adjustment entries (from `dependency-r06-r20`).
- **Tool-based output publication** (from `tool-based-output-publication`) ensures the workflow: apply tool → validate output → publish.

## Execution Checklist
1. **Check available outputs**: Confirm `source_rows` are present (they are in `starting_stock`).
2. **Apply `aggregate`** with grouping keys: period, store, and reporting line.
3. **Validate `store_totals`** is produced and matches the required format.
4. **Publish** the worksheet using `publish` when `store_totals` is present.

## Cautions
- **Avoid overwriting `source_rows`**: Do not use `map_lines` as it replaces `source_rows` with `mapped_rows`.
- **Ensure correct grouping**: Group by period, store, and reporting line to preserve year-end adjustments as separate entries.
- **Check work units**: Confirm sufficient work units remain for `aggregate` and `publish`.
- **Publication condition**: `publish` is only valid when `store_totals` is present in `available_outputs`.

Current observations and environment feedback always override this skill.