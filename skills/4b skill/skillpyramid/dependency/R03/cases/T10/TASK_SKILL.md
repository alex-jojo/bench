# Ledger Close: Period-Store Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals per period and store using pre-indexed account data and attached dictionaries, ensuring compliance with resource constraints and single-use processing rules.

## Possible Strategies
1. **Expand Groups**: Apply `expand_period` and `expand_store` to materialize period and store groupings.
2. **Map Lines**: Use `map_lines` with the attached dictionary to assign reporting lines.
3. **Aggregate Data**: Apply `aggregate` to produce `store_totals` by grouping on period and store.
4. **Publish**: Submit the worksheet once all required outputs are present.

## Retrieved Lessons
- **workflow-driven-worksheet-preparation**: Sequence expansions, mapping, and aggregation to align with deliverable requirements.
- **dependency-r03-r10**: Expand account, index, period, and map lines in sequence to generate reporting lines.
- **dependency-r03-r15**: `aggregate` is necessary for `store_totals`; avoid using `map_lines` for totals.

## Execution Checklist
1. **Expand Period**: Use `expand_period` to open period groups (required for grouping totals).
2. **Expand Store**: Use `expand_store` to open store groups (required for grouping totals).
3. **Map Lines**: Apply `map_lines` with `dictionary_attached` to assign reporting lines.
4. **Aggregate**: Use `aggregate` on mapped rows and expanded groups to generate `store_totals`.
5. **Publish**: Submit worksheet when `store_totals` and required outputs are present.

## Cautions
- **Single-use Operations**: Avoid reapplying tools already performed (e.g., `expand_period` cannot be reused).
- **Resource Limits**: Track work units (max 5) and calls (max 7) to avoid exceeding constraints.
- **Prerequisite Checks**: Ensure `dictionary_attached` and `account_index` are available before mapping.
- **Order Sensitivity**: Expand period and store before aggregation to ensure correct grouping.
- **Failure Modes**: Missing `store_totals` or unmet prerequisites void the candidate; use `inspect` to verify outputs.

Current observations and environment feedback always override this skill.