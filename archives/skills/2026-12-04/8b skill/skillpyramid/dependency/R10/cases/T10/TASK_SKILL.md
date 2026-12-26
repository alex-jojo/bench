# Generate Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` by expanding store, period, and account groups, mapping source data to reporting lines, and aggregating results using indexed data from starting_stock.

## Possible Strategies
1. Expand store, period, and account groups sequentially to generate source_rows.
2. Map original postings to reporting lines using the attached dictionary and indexed accounts.
3. Aggregate totals by period, store, and reporting line using the `aggregate` tool.

## Retrieved Lessons
- **dependency-r10-r07**: Use `expand-group` for store totals with indexed mapping. Expand store first, then index accounts, map lines, and aggregate.
- **dependency-r10-r08**: Sequentially expand store → period → account groups to generate `source_rows`.
- **dependency-r10-r04**: Expand account group when dictionary is attached to generate `account_expanded` for indexing.

## Execution Checklist
1. **Expand Store**: Use `expand_store` to generate `store_expanded` (outermost group).  
   - Verify `store_expanded` appears in `available_outputs` after expansion.
2. **Expand Period**: Use `expand_period` to generate `period_expanded` (next outermost group).  
   - Confirm `period_expanded` is available before proceeding.
3. **Expand Account**: Use `expand_account` to generate `account_expanded` (final outermost group).  
   - Ensure `account_expanded` is present in `available_outputs`.
4. **Map Lines**: Execute `map_lines` to produce `mapped_rows` using `account_expanded` and `dictionary_attached`.  
   - Validate `mapped_rows` is generated and available.
5. **Aggregate Totals**: Apply `aggregate` to derive `store_totals` from `mapped_rows`.  
   - Confirm `store_totals` is produced and matches deliverable requirements.
6. **Publish**: Submit the worksheet using `publish` once all outputs are complete.  
   - Ensure `store_totals` is the only deliverable and publication succeeds.

## Cautions
- **Irreversible Operations**: Expanding groups or mapping after required outputs exist voids the candidate. Verify `available_outputs` before proceeding.
- **Dictionary Dependency**: Confirm `dictionary_attached` is present in starting_stock before mapping operations.
- **Work Unit Limits**: Monitor remaining work units (5 available) during aggregation to avoid failed operations.
- **Group Order**: Expand groups in store → period → account sequence; alternative orders may require different workflows.
- **Prerequisite Checks**: Ensure `account_expanded` is generated before mapping, as it is missing in initially_missing_outputs.

Current observations and environment feedback always override this skill.