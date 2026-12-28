# Ledger Close: Deliver Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To generate store_totals by expanding store groups, mapping reporting lines, indexing accounts, and aggregating totals for each period.

## Possible Strategies
1. **Expand Store Group**: Use `expand_store` to materialize store_expanded, a prerequisite for mapping and aggregation.
2. **Index Accounts**: Apply `index_accounts` to create account_index, required for mapping lines.
3. **Map Reporting Lines**: Use `map_lines` to assign reporting lines after account_index and store_expanded are available.
4. **Aggregate Totals**: Apply `aggregate` to produce store_totals using mapped_rows and account_index.
5. **Publish Results**: Submit the worksheet once store_totals is generated and all prerequisites are met.

## Retrieved Lessons
- **expand_store → store_expanded**: Necessary for mapping lines (dependency-r07-r05).
- **index_accounts → account_index**: Required for mapping lines and aggregation (dependency-r07-r07).
- **map_lines → mapped_rows**: Depends on account_index and store_expanded (dependency-r07-r05).
- **aggregate → store_totals**: Final step after mapping and indexing (dependency-r07-r07).

## Execution Checklist
1. **Check for store_expanded**: If missing, apply `expand_store`.
2. **Check for account_index**: If missing, apply `index_accounts`.
3. **Check for mapped_rows**: If missing, apply `map_lines` after store_expanded and account_index are available.
4. **Apply aggregate**: Generate store_totals using mapped_rows and account_index.
5. **Publish**: Submit the worksheet when store_totals is present and all deliverable criteria are met.

## Cautions
- **Single-use processing**: Reapplying `expand_store` or `index_accounts` after they’ve been used voids the candidate.
- **Prerequisite checks**: Ensure `store_expanded` and `account_index` are available before mapping or aggregating.
- **Resource constraints**: Monitor work units to avoid exceeding limits during expansions or aggregations.
- **Publication validation**: Only publish when store_totals is explicitly generated and the worksheet meets the target deliverable.

Current observations and environment feedback always override this skill.