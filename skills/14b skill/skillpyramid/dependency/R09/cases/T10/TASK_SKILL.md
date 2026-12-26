# Ledger Close 10 Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform worksheet aggregation to deliver one signed total per period, store, and reporting line using the `store_totals` output.

## Possible Strategies
1. Expand account group to unlock source rows
2. Map source rows to reporting lines
3. Aggregate by period, store, and reporting line
4. Publish final store_totals

## Retrieved Lessons
- **group-expansion-for-key-materialization**: Use `expand_account` to materialize account group and expose `source_rows` before mapping
- **dependency-r09-r15**: Account expansion is mandatory prerequisite for `map_lines` (missing `source_rows` voids candidate)
- **dependency-r09-r06**: When `account_index` and `dictionary_attached` are in starting_stock, skip index/load steps

## Execution Checklist
1. Check if `account_expanded` exists in available_outputs
   - If missing, apply `expand_account` (costs 1 call, 1 work unit)
2. Verify `source_rows` are available (produced by `expand_account`)
3. Apply `map_lines` to assign reporting lines (costs 1 call, 1 work unit)
4. Confirm `mapped_rows` is available
5. Apply `aggregate` with grouping keys: period, store, reporting line (costs 1 call, 1 work unit)
6. Verify `store_totals` is produced
7. Apply `publish` to complete the order (costs 1 call, 0 work units)

## Cautions
- Never reuse operations already performed by supplier (single-use processing)
- Confirm `source_rows` exist before applying `map_lines` (missing voids candidate)
- Monitor work unit consumption (5 available) and call limits (7 remaining)
- Avoid expanding period/store groups unless explicitly required for aggregation
- Publication only succeeds when `store_totals` is available

Current observations and environment feedback always override this skill.