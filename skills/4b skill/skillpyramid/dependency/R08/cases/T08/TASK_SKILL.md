# Hierarchical Grouping and Aggregation for Period-Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Define a reusable workflow for expanding period and store groups, loading account dictionaries, mapping reporting lines, and aggregating totals to produce signed period-store totals while preserving year-end adjustment entries.

## Possible Strategies
1. **Expand Groups**: Ensure `period_expanded` and `store_expanded` are present (already available in starting stock).
2. **Index Accounts**: Apply `index_accounts` to generate `account_index` if missing.
3. **Load Dictionary**: Use `load_dictionary` to attach account dictionaries if `dictionary_attached` is missing.
4. **Map Lines**: Apply `map_lines` to assign reporting lines using `source_rows` and `dictionary_attached`.
5. **Aggregate Totals**: Use `aggregate` to produce `store_totals` by period-store grouping.
6. **Publish**: Submit the worksheet for publication once `store_totals` is validated.

## Retrieved Lessons
- **hierarchical-grouping-and-processing-for-publication**: Sequential group expansion and downstream processing for publication.
- **group-expansion-sequence-for-publication**: Ensure period → store expansion order to avoid candidate voiding.
- **dependency-r08-r20**: Preserve year-end adjustments by ensuring aggregation respects unaltered entries.

## Execution Checklist
- **Check for `account_index`**: If missing, apply `index_accounts` to generate it.
- **Check for `dictionary_attached`**: If missing, apply `load_dictionary` to attach the account dictionary.
- **Apply `map_lines`**: Use `source_rows` and `dictionary_attached` to map reporting lines.
- **Apply `aggregate`**: Generate `store_totals` by grouping period and store.
- **Publish**: Submit the worksheet once `store_totals` meets the target criteria.

## Cautions
- Avoid re-applying already completed operations (e.g., `expand_period`, `expand_store`).
- Ensure `aggregate` respects year-end adjustment preservation by not combining adjustment entries.
- Publication requires explicit validation of `store_totals` before submission.
- If `account_index` is already present, skip `index_accounts`.
- If `dictionary_attached` is already present, skip `load_dictionary`.

Current observations and environment feedback always override this skill.