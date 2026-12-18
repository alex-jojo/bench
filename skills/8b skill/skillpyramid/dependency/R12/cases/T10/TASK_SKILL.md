# Generate Store Totals via Dictionary Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store_totals by mapping source data through an attached dictionary, expanding period/store groups, and aggregating totals per period, store, and reporting line.

## Possible Strategies
1. Confirm `dictionary_attached` and `account_index` are available from starting_stock.
2. Expand `period_expanded` and `store_expanded` groups if not already open.
3. Use `map_lines` to assign reporting lines to postings, producing `mapped_rows`.
4. Run `aggregate` on `mapped_rows` and `store_expanded` to generate `store_totals`.
5. Publish the worksheet once `store_totals` is confirmed.

## Retrieved Lessons
- **dependency-r12-r07**: Load dictionary (already attached via starting_stock), map lines, aggregate to store_totals.
- **dependency-r12-r10**: Expand store/period groups, load dictionary, map lines for reporting-line detail.
- **dependency-r12-r20**: Expand period/store groups before mapping to unlock source_rows.

## Execution Checklist
- **Inspect** available_outputs to confirm `dictionary_attached` and `account_index` are present.  
- **Expand period** group using `expand_period` if `period_expanded` is missing.  
- **Expand store** group using `expand_store` if `store_expanded` is missing.  
- **Map lines** using `map_lines` to produce `mapped_rows` (requires `dictionary_attached` and expanded groups).  
- **Aggregate** using `aggregate` with `mapped_rows` and `store_expanded` to generate `store_totals`.  
- **Publish** the worksheet once `store_totals` appears in available_outputs.  

## Cautions
- Skip dictionary loading if `dictionary_attached` is already in starting_stock.  
- Avoid redundant expansions of already-open groups (check `available_outputs` first).  
- Monitor work_units: `aggregate` and `map_lines` consume 1 work unit each.  
- Publication ends the order immediately—ensure `store_totals` meets deliverable requirements before calling `publish`.  

Current observations and environment feedback always override this skill.