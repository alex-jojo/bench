# Ledger Close: Period-Store Total Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals per period and reporting line by expanding period groups, mapping reporting lines, and aggregating data.

## Possible Strategies
1. **Expand Period Group**: Use `expand_period` to materialize period-level keys.
2. **Load Dictionary**: Attach the account dictionary to enable mapping.
3. **Map Reporting Lines**: Assign lines to postings using `map_lines`.
4. **Aggregate Data**: Use `aggregate` to produce store_totals per period and reporting line.
5. **Publish**: Submit the worksheet when store_totals meet the required structure.

## Retrieved Lessons
- **Group Expansion Sequence**: Expand period and account groups before mapping (dependency-r04-r08).
- **Dictionary Attachment**: Load the dictionary to enable mapping (dependency-r04-r07).
- **Aggregation Validation**: Ensure `mapped_rows` and `dictionary_attached` are available before aggregating (dependency-r04-r07).

## Execution Checklist
1. **Check Starting Stock**: Confirm `store_expanded` is available (already provided).
2. **Expand Period**: Run `expand_period` to expose period group.
3. **Load Dictionary**: Execute `load_dictionary` to attach account dictionary.
4. **Map Lines**: Use `map_lines` to assign reporting lines after dictionary is loaded.
5. **Aggregate**: Apply `aggregate` to generate `store_totals` using mapped rows.
6. **Publish**: Submit worksheet when `store_totals` match the required per-period, per-store, and per-reporting-line structure.

## Cautions
- **Avoid Reapplication**: Do not re-run `expand_period` or `load_dictionary` if already performed.
- **Prerequisite Checks**: Ensure `period_expanded` and `dictionary_attached` are available before mapping.
- **Work Unit Management**: Track work units across all steps to avoid exceeding limits.
- **Publication Validation**: Verify `store_totals` structure before publishing to prevent candidate voids.

Current observations and environment feedback always override this skill.