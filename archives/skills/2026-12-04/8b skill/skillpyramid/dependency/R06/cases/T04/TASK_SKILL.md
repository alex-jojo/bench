# Store Totals Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store totals by expanding period and store groups, indexing accounts, mapping lines, and aggregating data to meet deliverable requirements for signed totals per period, store, and reporting line.

## Possible Strategies
1. Expand period and store groups to unlock necessary grouping keys.
2. Index accounts to link source accounts to supplier records.
3. Map source rows to reporting lines using the dictionary.
4. Aggregate totals by store and period using the mapped data.
5. Publish the worksheet once store_totals is available.

## Retrieved Lessons
- **Group Expansion**: Expand period and store groups first to enable aggregation (from `dependency-r06-r02`, `dependency-r06-r18`).
- **Indexing and Mapping**: Index accounts and map lines to ensure prerequisites for aggregation (from `dependency-r06-r07`, `dependency-r06-r10`).
- **Sequential Processing**: Aggregate only after all grouping and mapping steps are complete (from `dependency-r06-r07`).

## Execution Checklist
1. **Check Available Outputs**: Confirm `base_worksheet` is present and `dictionary_attached` is loaded (if required).  
2. **Expand Groups**:  
   - Apply `expand_period` to generate `period_expanded`.  
   - Apply `expand_store` to generate `store_expanded`.  
3. **Index Accounts**: Use `index_accounts` to produce `account_index`.  
4. **Map Lines**: Execute `map_lines` to assign reporting lines to source rows.  
5. **Aggregate Totals**: Run `aggregate` to generate `store_totals` grouped by period, store, and reporting line.  
6. **Publish**: Call `publish` if `store_totals` is available in `available_outputs` and all prerequisites are met.  

## Cautions
- **Single-Use Tools**: Reapplying expansion tools after outputs are available voids the candidate.  
- **Prerequisites**: Ensure `dictionary_attached` and expanded groups are present before mapping.  
- **Work Units**: Monitor remaining work units; aggregation costs 1 unit.  
- **Order Dependency**: Aggregate only after all grouping and mapping steps are complete.  

Current observations and environment feedback always override this skill.