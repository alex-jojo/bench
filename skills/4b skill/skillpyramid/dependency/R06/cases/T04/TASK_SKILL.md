# Process Worksheet for Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals (store_totals) by expanding period/store groups, mapping reporting lines, indexing accounts, and aggregating data.

## Possible Strategies
1. **Expand period and store groups** to materialize period_expanded and store_expanded.
2. **Index accounts** to link source accounts to supplier records.
3. **Map lines** to assign reporting lines using period_expanded and store_expanded.
4. **Aggregate** by store and period to produce store_totals.
5. **Publish** the final worksheet when store_totals are validated.

## Retrieved Lessons
- **Group-oriented workflow**: Expand groups first, then index/mapping, followed by aggregation (group-oriented-workflow-for-worksheet-preparation).
- **Mapping strategy**: Use `map_lines` after `expand_period`, `expand_store`, and `index_accounts` (dependency-r06-r10).
- **Aggregation pathway**: Combine `index_accounts`, `map_lines`, and `aggregate` to produce `store_totals` (dependency-r06-r07).

## Execution Checklist
1. **Expand period** (`expand_period`) to generate `period_expanded`.
2. **Expand store** (`expand_store`) to generate `store_expanded`.
3. **Index accounts** (`index_accounts`) to create `account_index`.
4. **Map lines** (`map_lines`) to produce `mapped_rows` (requires `period_expanded`, `store_expanded`, and `account_index`).
5. **Aggregate** (`aggregate`) to generate `store_totals` (requires `mapped_rows`).
6. **Publish** (`publish`) when `store_totals` are present and no irreversible failures occur.

## Cautions
- **Single-use operations**: Once applied (e.g., `expand_period`), these tools cannot be reused. Ensure all prerequisites are met before applying.
- **Order dependency**: Expansions must precede indexing/mapping. Avoid redundant steps like `aggregate` unless required.
- **Publication criteria**: `publish` is only valid when `store_totals` are present and the worksheet meets deliverable requirements (e.g., correct grouping, no conflicts).
- **Resource constraints**: Use work units efficiently; each operation costs 1 work unit. Monitor remaining calls to avoid exceeding limits.