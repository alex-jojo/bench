# Group Expansion and Aggregation for Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform data processing to generate signed totals per period, store, and reporting line by expanding relevant groups, mapping lines, and aggregating data.

## Possible Strategies
1. **Load the account dictionary** to link accounts to supplier records.
2. **Expand the store group** to access source rows for mapping.
3. **Map reporting lines** to original postings using the expanded store data.
4. **Aggregate data** by period and store to produce `store_totals`.
5. **Publish** the final worksheet when `store_totals` is generated.

## Retrieved Lessons
- **Group Expansion and Publication Pattern**: Expand a group (store) to materialize its output (`store_expanded`) before publication.
- **Reporting-line Mapping**: `map_lines` requires `store_expanded` and `dictionary_attached` to assign reporting lines.
- **Aggregation Workflow**: `aggregate` produces `store_totals` when `dictionary_attached` and `mapped_rows` are present.

## Execution Checklist
1. **Check for dictionary attachment**: If `dictionary_attached` is missing, call `load_dictionary`.
2. **Expand store group**: If `store_expanded` is missing, call `expand_store`.
3. **Map reporting lines**: If `mapped_rows` is missing, call `map_lines` after `store_expanded` and `dictionary_attached` are present.
4. **Aggregate data**: If `store_totals` is missing, call `aggregate` after `mapped_rows` is generated.
5. **Publish**: Call `publish` when `store_totals` is present and the worksheet meets the deliverable.

## Cautions
- Avoid reapplying already performed operations (e.g., `load_dictionary` or `expand_store`).
- Ensure `store_expanded` is available before `map_lines` or `aggregate`.
- If `store_totals` is already present, skip aggregation and proceed to publish.
- Single-use tools (e.g., `load_dictionary`) cannot be reapplied once completed.
- If `expand_account` or `expand_period` are unnecessary, omit them to save work units.

Current observations and environment feedback always override this skill.