# Generate Store Totals Per Period, Store, and Reporting Line

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `store_totals` deliverable with grouped totals per period, store, and reporting line by expanding required groups, mapping lines, and aggregating data.

## Possible Strategies
1. Expand store group to access store-level data
2. Load account dictionary for mapping references
3. Expand account group to expose source rows
4. Map original postings to reporting lines using account index
5. Aggregate mapped data into store_totals using period and store grouping keys
6. Publish final worksheet with signed totals

## Retrieved Lessons
- **Group Expansion**: Use `expand_store` first since `period_expanded` is already available from starting_stock (dependency-r01-r01)
- **Dictionary Dependency**: `load_dictionary` must precede account expansion (dependency-r01-r05)
- **Sequential Mapping**: Account expansion is required to expose `source_rows` needed for `map_lines` (dependency-r01-r07)
- **Aggregation Requirements**: `aggregate` needs `mapped_rows` and grouping keys (dependency-r01-r07)

## Execution Checklist
1. **Verify Initial State**: Confirm `period_expanded` is available (already in starting_stock)
2. **Expand Store Group**: 
   - Action: `expand_store`
   - Check: Confirm `store_expanded` appears in `available_outputs` via `inspect`
3. **Load Dictionary**: 
   - Action: `load_dictionary`
   - Check: Validate `dictionary_attached` appears in `available_outputs`
4. **Expand Account Group**: 
   - Action: `expand_account`
   - Check: Confirm `account_expanded` is now available
5. **Map Reporting Lines**: 
   - Action: `map_lines`
   - Check: Verify `mapped_rows` appears in `available_outputs`
6. **Aggregate Totals**: 
   - Action: `aggregate`
   - Check: Ensure `store_totals` is generated with period/store/reporting line grouping
7. **Publish Worksheet**: 
   - Action: `publish`
   - Check: Confirm publication succeeds with `store_totals` as final output

## Cautions
- **Order Sensitivity**: Store expansion must precede account expansion to maintain data flow
- **Resource Limits**: 6 work units are available - aggregation (1 unit) and publish (0 units) are free, but 5 calls will be used
- **Prerequisite Checks**: All group expansions must complete before mapping can occur
- **No Redundancy**: Cannot re-express already expanded groups (store_expanded/account_expanded)
- **Dictionary Dependency**: Failure to load dictionary will block account expansion and mapping

Current observations and environment feedback always override this skill.