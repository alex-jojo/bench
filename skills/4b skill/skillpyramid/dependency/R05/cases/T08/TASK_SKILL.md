# Ledger Close: Period-Store Total Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate signed totals per period, store, and reporting line while preserving year-end adjustment entries in the worksheet.

## Possible Strategies
1. **Load the account dictionary** to enable mapping of source accounts to reporting lines.
2. **Expand account, period, and store groups** to unlock source data and grouping keys.
3. **Map source rows to reporting lines** to ensure correct association with period/store details.
4. **Aggregate mapped rows** to produce store_totals, ensuring totals align with the deliverable's requirements.

## Retrieved Lessons
- **Load dictionary** (`load_dictionary`) is required to attach the account dictionary, as its absence would prevent mapping.
- **Expand groups** (`expand_account`, `expand_period`, `expand_store`) are prerequisites for accessing source data and grouping keys.
- **Map lines** (`map_lines`) ensures source rows are correctly associated with reporting lines, period, and store.
- **Aggregate** (`aggregate`) produces store_totals by grouping, but must be applied after mapping to ensure correct totals.

## Execution Checklist
1. **Check for dictionary attachment**: If `dictionary_attached` is missing, call `load_dictionary`.
2. **Expand groups**: Ensure `account_expanded`, `period_expanded`, and `store_expanded` are available.
3. **Map source rows**: Call `map_lines` to assign reporting lines to source rows.
4. **Aggregate totals**: Use `aggregate` to generate `store_totals` from mapped rows.
5. **Publish**: Submit the worksheet for delivery once `store_totals` is generated and meets the deliverable criteria.

## Cautions
- **Aggregation overwrites data**: Using `aggregate` replaces `mapped_rows` with `store_totals`, which may remove original entries. Ensure the task's requirement to preserve entries is compatible with this behavior.
- **Dictionary dependency**: `load_dictionary` is critical for mapping; skipping it will prevent valid totals.
- **Order dependency**: `map_lines` must precede `aggregate` to ensure correct grouping and totals.
- **Resource constraints**: Limited work units (4) require minimal steps; avoid redundant operations.

Current observations and environment feedback always override this skill.