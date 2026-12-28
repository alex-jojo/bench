# Store Close Deliverable Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level totals per period and reporting line by expanding groups, indexing accounts, mapping lines, and final aggregation.

## Possible Strategies
1. **Expand Groups**: Use `expand_store` and `expand_period` to materialize store and period groups.
2. **Index Data**: Apply `index_accounts` to build batch indexes for source account mapping.
3. **Map Lines**: Use `map_lines` to assign reporting lines to original postings.
4. **Aggregate**: Apply `aggregate` to produce `store_totals` for submission.
5. **Publish**: Submit the worksheet when `store_totals` is validated.

## Retrieved Lessons
- **Deliverable Materialization Pattern**: Ensures dependencies (expansion → indexing → mapping → aggregation) are respected.
- **Store Close Schedule Processing**: Confirms `index_accounts` → `map_lines` → `aggregate` → `publish` is a valid sequence for store totals.

## Execution Checklist
1. **Expand Store Group**: Use `expand_store` to generate `store_expanded` (required for store-level processing).
2. **Expand Period Group**: Use `expand_period` to generate `period_expanded` (required for period-specific totals).
3. **Index Accounts**: Apply `index_accounts` to create `account_index` for source account mapping.
4. **Map Reporting Lines**: Use `map_lines` to assign reporting lines to original postings, requiring `dictionary_attached` and `account_index`.
5. **Aggregate Totals**: Apply `aggregate` to produce `store_totals` for submission.
6. **Publish**: Submit the worksheet via `publish` when `store_totals` is present and meets deliverable criteria.

## Cautions
- **Single-Use Processing**: Once applied, operations like `expand_store` or `aggregate` cannot be reused.
- **Order Dependency**: Missing prerequisites (e.g., `account_index` before `map_lines`) invalidate previous steps.
- **Publication Condition**: `publish` is only valid when `store_totals` is fully materialized and validated.
- **Resource Constraints**: Limited work units (7) and release candidates (1) require minimal, irreversible steps.

Current observations and environment feedback always override this skill.