# Ledger Close Aggregate

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals by expanding period and store groups, mapping lines, and aggregating data to meet the deliverable requirement of "one signed total per period, store, and reporting line."

## Possible Strategies
1. **Expand Period and Store Groups**: Use `expand_period` and `expand_store` to unlock necessary data structures.
2. **Map Lines**: Apply `map_lines` to assign reporting lines to source rows.
3. **Aggregate Data**: Use `aggregate` to produce `store_totals` for publication.
4. **Publish**: Submit the worksheet once `store_totals` is confirmed.

## Retrieved Lessons
- **Expand Period and Store**: Required to unlock `source_rows` and `store_expanded` for mapping (dependency-r05-r08).
- **Map Lines**: Necessary to generate `mapped_rows` for aggregation (dependency-r05-r05).
- **Aggregate**: Directly produces `store_totals` when `mapped_rows` are available (dependency-r05-r01).
- **Publish**: Valid only when `store_totals` is present (dependency-r05-r08).

## Execution Checklist
1. **Check Prerequisites**: Ensure `dictionary_attached` is already present (from starting stock).
2. **Expand Period**: Apply `expand_period` to generate `period_expanded`.
3. **Expand Store**: Apply `expand_store` to generate `store_expanded`.
4. **Map Lines**: Use `map_lines` to create `mapped_rows` from `source_rows`.
5. **Aggregate**: Run `aggregate` to produce `store_totals`.
6. **Publish**: Submit the worksheet using `publish` once `store_totals` is confirmed.

## Cautions
- **No Redundancy**: Avoid reapplying tools already used (e.g., `expand_period` after `expand_store`).
- **Prerequisite Checks**: Ensure `source_rows` and `mapped_rows` are available before aggregation.
- **Work Unit Limits**: Each step consumes one work unit; plan steps to stay within 5 units.
- **Publication Conditions**: Only publish when `store_totals` is explicitly generated and validated.

Current observations and environment feedback always override this skill.