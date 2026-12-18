# Store Totals Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store_totals by expanding required groups, mapping reporting lines, and aggregating totals per period, store, and reporting line.

## Possible Strategies
1. Expand missing groups (period/account) to unlock source data
2. Load account dictionary for line mapping
3. Map source rows to reporting lines
4. Index accounts for aggregation
5. Execute aggregation to produce store_totals
6. Publish final output

## Retrieved Lessons
- Use `expand_period` and `expand_account` to unlock source data (from dependency-r03-r16)
- Load dictionary (`load_dictionary`) before mapping lines (from dependency-r03-r07)
- Sequence mapping (`map_lines`) after group expansions (from dependency-r03-r07)
- Aggregate only after complete mapping and indexing (from dependency-r03-r07)

## Execution Checklist
1. **Check prerequisites**: Confirm `store_expanded` is available from starting_stock
2. **Expand period**: Use `expand_period` to produce `period_expanded`
3. **Verify period expansion**: Confirm `period_expanded` appears in `available_outputs`
4. **Expand account**: Use `expand_account` to produce `account_expanded`
5. **Verify account expansion**: Confirm `account_expanded` appears in `available_outputs`
6. **Load dictionary**: Use `load_dictionary` to produce `dictionary_attached`
7. **Map lines**: Use `map_lines` to produce `mapped_rows`
8. **Index accounts**: Use `index_accounts` to produce `account_index`
9. **Aggregate totals**: Use `aggregate` to produce `store_totals`
10. **Publish**: Use `publish` when `store_totals` is available and work units remain

## Cautions
- Missing group expansions (period/account) will void aggregation
- Insufficient work units (6 available) may disrupt workflow
- Prerequisite outputs must be available before aggregation
- Do not skip mapping or indexing steps
- Period expansion is critical for mapping success

Current observations and environment feedback always override this skill.