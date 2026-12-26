# Ledger Close: Period-Store Aggregation with Batch Preservation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process financial worksheets to generate store_totals with per-period/store reporting line totals, preserving year-end adjustment entries.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary if missing.
2. **Index Accounts**: Build account index using dictionary and expanded account data.
3. **Map Lines**: Assign reporting lines to source postings.
4. **Aggregate**: Generate store_totals by period and store.
5. **Publish**: Submit worksheet once deliverables are met.

## Retrieved Lessons
- **sequential-group-expansion-mapping**: Use pre-expanded groups (account, period, store) to avoid redundant expansions.
- **dependency-r10-r07**: Follow `index_accounts → map_lines → aggregate` sequence for reporting-line totals.
- **dependency-r10-r04**: Use `index_accounts` directly when dictionary is available, bypassing expansions.

## Execution Checklist
1. **Check Dictionary**: If `dictionary_attached` is missing, call `load_dictionary`.
2. **Index Accounts**: Run `index_accounts` to create `account_index` using `dictionary_attached` and `account_expanded`.
3. **Map Lines**: Execute `map_lines` to assign reporting lines, leveraging `account_index` and pre-expanded groups.
4. **Aggregate Totals**: Apply `aggregate` with grouping keys (period, store) to produce `store_totals`.
5. **Publish**: Use `publish` once `store_totals` is populated and year-end adjustments are preserved.

## Cautions
- **Avoid Redundancy**: Do not re-expand groups if they are already present in starting_stock.
- **Grouping Keys**: Ensure `aggregate` uses correct keys (period, store) to match deliverable requirements.
- **Batch Preservation**: Verify year-end adjustments remain separate entries with equal signed amounts.
- **Resource Limits**: Track work units and release candidates to avoid exceeding constraints.

Current observations and environment feedback always override this skill.