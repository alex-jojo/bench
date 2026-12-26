# Process Worksheet for Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform hierarchical data aggregation to generate signed totals per period, store, and reporting line using minimal operations.

## Possible Strategies
1. Expand store, period, and account groups to materialize grouping keys.
2. Index accounts using the pre-loaded dictionary.
3. Map reporting lines to source postings.
4. Aggregate data to produce store_totals.
5. Publish the worksheet once deliverables are met.

## Retrieved Lessons
- **Sequential Group Expansion**: Expand store → period → account groups first (dependency-r10-r10).
- **Indexing and Mapping**: Use `index_accounts` and `map_lines` to prepare data for aggregation (dependency-r10-r07).
- **Aggregation Workflow**: Apply `aggregate` after mapping to generate store_totals (sequential-group-expansion-mapping).

## Execution Checklist
1. **Expand Store**: Use `expand_store` to materialize store_expanded (required for grouping).
2. **Expand Period**: Use `expand_period` to materialize period_expanded (required for grouping).
3. **Expand Account**: Use `expand_account` to materialize account_expanded (required for indexing).
4. **Index Accounts**: Apply `index_accounts` to link accounts to supplier records (requires dictionary_attached from starting stock).
5. **Map Lines**: Use `map_lines` to assign reporting lines (requires account_index and account_expanded).
6. **Aggregate**: Apply `aggregate` to produce store_totals (requires mapped_rows and grouping keys).
7. **Publish**: Submit worksheet via `publish` once store_totals is present.

## Cautions
- **Single-Use Operations**: Once applied, operations like `expand_store` or `index_accounts` cannot be reused. Missing prerequisites (e.g., `dictionary_attached`) void prior steps.
- **Order Sensitivity**: Group expansions must follow strict order (store → period → account) for proper context.
- **Work Unit Limits**: Each operation consumes 1 work unit; ensure steps fit within 7 available units.
- **Publication Conditions**: `publish` is only valid when `store_totals` is explicitly present in `available_outputs`.

Current observations and environment feedback always override this skill.