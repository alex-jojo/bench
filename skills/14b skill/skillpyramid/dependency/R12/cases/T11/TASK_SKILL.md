# Source Row Unlocking Through Group Expansion  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Unlock the `source_rows` output required for the deliverable by expanding the `period` and `store` groups, leveraging the already available `account_expanded` from starting_stock.  

## Possible Strategies  
1. Expand the `period` group to unlock `source_rows` (as required by dependency-r12-r20).  
2. Expand the `store` group to ensure `source_rows` is fully accessible (as observed in dependency-r12-r20 and dependency-r12-r08).  
3. Verify `source_rows` is available in `available_outputs` before proceeding to publication.  

## Retrieved Lessons  
- **group-expansion-for-output-unlocking**: Expanding groups like `period` and `store` is critical to unlock outputs like `source_rows`.  
- **dependency-r12-r20**: Expanding `store` and `period` groups directly enables `source_rows` without requiring further mapping or aggregation.  
- **dependency-r12-r08**: Multi-group expansion (account, store, period) can unlock `source_rows`, but `account_expanded` is already present in starting_stock, so redundant expansion should be avoided.  

## Execution Checklist  
1. **Expand the period group** using `expand_period` (costs 1 work unit).  
2. **Expand the store group** using `expand_store` (costs 1 work unit).  
3. **Inspect available_outputs** to confirm `source_rows` is now present.  
4. **Publish** using the submission tool when `source_rows` is available (no work unit cost).  

## Cautions  
- Avoid expanding `account` again, as `account_expanded` is already in starting_stock (redundant expansion would void the candidate).  
- Ensure `expand_period` and `expand_store` are completed before checking for `source_rows`.  
- Do not apply `map_lines` or `aggregate` if `source_rows` is the deliverable (these operations replace `source_rows` with other outputs).  
- Monitor remaining work units: both expansions consume 1 unit each, leaving 0 for further processing.  

Current observations and environment feedback always override this skill.