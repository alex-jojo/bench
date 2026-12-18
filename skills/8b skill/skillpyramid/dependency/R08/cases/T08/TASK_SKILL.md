# Year-End Adjustment Aggregation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Aggregate source rows into store_totals with signed totals per period, store, and reporting line, while preserving year-end adjustment batch entries.

## Possible Strategies
1. Load the account dictionary to enable mapping
2. Index accounts to link source accounts to supplier keys
3. Map source rows to reporting lines using expanded groups
4. Aggregate mapped rows into store_totals with required grouping keys

## Retrieved Lessons
- **Dictionary Attachment**: Use `load_dictionary` to attach the account dictionary (dependency-r08-r17)
- **Group Expansion**: Ensure `account_expanded`, `period_expanded`, and `store_expanded` are available from starting_stock
- **Mapping Workflow**: Follow the sequence of index_accounts → load_dictionary → map_lines (dependency-r08-r06)
- **Aggregation**: Use `aggregate` to produce store_totals with period/store/reporting line grouping

## Execution Checklist
1. **Verify Prerequisites**: Confirm `account_expanded`, `period_expanded`, `store_expanded`, and `source_rows` are in available_outputs
2. **Load Dictionary**: Execute `load_dictionary` to attach account dictionary (produces `dictionary_attached`)
3. **Index Accounts**: Run `index_accounts` to create `account_index` linking source accounts to keys
4. **Map Lines**: Apply `map_lines` using `account_index` and `dictionary_attached` to produce `mapped_rows`
5. **Aggregate**: Use `aggregate` on `mapped_rows` to generate `store_totals` grouped by period, store, and reporting line
6. **Publish**: Submit `store_totals` via `publish` when all grouping keys match deliverable requirements

## Cautions
- **Preservation**: Ensure mapping doesn't merge year-end adjustments with regular entries
- **Single-Use**: Reusing group expansions or mapping steps voids the candidate
- **Prerequisites**: Missing `dictionary_attached` or `account_index` prevents mapping
- **Work Units**: This workflow uses 4 work units (load_dictionary, index_accounts, map_lines, aggregate) - verify remaining_work_units ≥ 4 before starting
- **Grouping Keys**: Confirm aggregation uses exact keys: period, store, and reporting line

Current observations and environment feedback always override this skill.