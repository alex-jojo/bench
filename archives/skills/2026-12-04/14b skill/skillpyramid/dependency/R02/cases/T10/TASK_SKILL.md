# Expand-Map-Aggregate Store Totals  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate store_totals by expanding account/period/store groups, mapping source rows to reporting lines, and aggregating by period-store-line dimensions.  

## Possible Strategies  
1. Expand account, period, and store groups to unlock source_rows.  
2. Map source rows to reporting lines using existing account_index and dictionary_attached.  
3. Aggregate mapped rows into store_totals by period-store-line groups.  
4. Publish the final worksheet.  

## Retrieved Lessons  
- **dependency-r02-r08**: Expanding groups (period → store → account) unlocks source_rows for publication.  
- **index-accounts-map-lines**: Reuse account indexing and line mapping to generate mapped_rows.  
- **dependency-r02-r07**: Aggregation produces store_totals after mapping completes.  

## Execution Checklist  
1. **Expand Groups**: Apply `expand_account`, `expand_period`, and `expand_store` to expose source_rows.  
   - *Verify*: Confirm `source_rows` appears in `available_outputs` after expansion.  
2. **Map Lines**: Apply `map_lines` to assign reporting lines to source rows.  
   - *Verify*: Confirm `mapped_rows` appears in `available_outputs`.  
3. **Aggregate**: Apply `aggregate` to produce `store_totals` by grouping on period, store, and reporting line.  
   - *Verify*: Confirm `store_totals` appears in `available_outputs`.  
4. **Publish**: Use `publish` to submit the worksheet.  

## Cautions  
- Avoid redundant expansions if groups are already open.  
- Ensure `dictionary_attached` is initialized before mapping.  
- Monitor work_units: This sequence consumes 5 units (1 per expand, map, aggregate).  
- If `mapped_rows` or `store_totals` already exist, skip prior steps to avoid voiding the candidate.  

Current observations and environment feedback always override this skill.