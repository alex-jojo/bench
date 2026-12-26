# Store Totals Publication Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals grouped by period and reporting line using mapped source data, then publish the final output.

## Possible Strategies
1. Verify account_index and dictionary_attached are available from starting_stock
2. Expand required groups (period, store) using expand-group-publish
3. Map source rows to reporting lines with map_lines
4. Aggregate mapped data into store_totals
5. Publish the completed worksheet

## Retrieved Lessons
- **dependency-r01-r07**: Confirms load_dictionary → map_lines → aggregate → publish sequence for store_totals
- **expand-group-publish**: Provides reusable pattern for expanding period/store groups and immediate publication
- **dependency-r01-r05**: Validates mapping requires expanded groups and account_index

## Execution Checklist
1. **Inspect Initial State**: Confirm `account_index` and `dictionary_attached` are present in `available_outputs`
2. **Expand Period**: Use `expand_group_publish` for period expansion (produces `period_expanded`)
3. **Expand Store**: Use `expand_group_publish` for store expansion (produces `store_expanded`)
4. **Map Lines**: Apply `map_lines` to create `mapped_rows` using `account_index` and expanded groups
5. **Aggregate Totals**: Use `aggregate` to produce `store_totals` grouped by period and reporting line
6. **Publish**: Submit worksheet with `publish` when `store_totals` is available

## Cautions
- **Prerequisite Check**: Ensure `account_index` and `dictionary_attached` exist before mapping
- **Group Order**: Period and store expansions must occur before mapping
- **Work Units**: 5 work units remain for aggregation and publication
- **Publication Readiness**: Confirm `store_totals` is fully formed before final submission
- **Call Limits**: 7 calls remain for the sequence of operations

Current observations and environment feedback always override this skill.