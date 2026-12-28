# Ledger Close Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform hierarchical data processing to generate period-specific store totals, ensuring compliance with the target deliverable of "one signed total per period, store and reporting line."

## Possible Strategies
1. Expand period and store groups to materialize structured outputs.
2. Map reporting lines using the attached dictionary.
3. Aggregate totals by period/store using the expanded data.
4. Publish the final store_totals output.

## Retrieved Lessons
- **Group Expansion Preprocessing**: Expand period (`expand_period`), store (`expand_store`), and account (`expand_account`) groups to generate required expanded outputs.
- **Mapping with Dictionary**: Use `map_lines` after `expand_account`, `expand_store`, and `dictionary_attached` to assign reporting lines.
- **Aggregation**: Apply `aggregate` to produce `store_totals` after ensuring all prerequisite expansions are complete.
- **Publication**: `publish` is valid only when `store_totals` is present and the worksheet meets the target deliverable.

## Execution Checklist
1. **Expand Period Group**: Apply `expand_period` to generate `period_expanded` (required for downstream operations).
2. **Expand Store Group**: Apply `expand_store` to generate `store_expanded` (required for aggregation).
3. **Expand Account Group**: Apply `expand_account` to generate `account_expanded` (required for mapping lines).
4. **Map Reporting Lines**: Apply `map_lines` using `dictionary_attached` to produce `mapped_rows`.
5. **Aggregate Totals**: Apply `aggregate` to generate `store_totals` by grouping on period and store.
6. **Publish Result**: Apply `publish` to submit the final worksheet when `store_totals` is valid.

## Cautions
- **Single-Use Processing**: Once an operation (e.g., `expand_period`) is applied, it cannot be reapplied. Missing prerequisites (e.g., `store_expanded`) void subsequent operations.
- **Work Unit Constraints**: Each operation costs one work unit. With 5 work units available, prioritize critical steps (e.g., expansions) to avoid resource exhaustion.
- **Publication Triggers**: `publish` is only valid when `store_totals` is present and the worksheet meets the target deliverable. Missing `store_expanded` or `account_expanded` will prevent publication.
- **Order Dependency**: Expansions must precede mapping and aggregation. Reordering may invalidate prerequisites or void operations.

Current observations and environment feedback always override this skill.