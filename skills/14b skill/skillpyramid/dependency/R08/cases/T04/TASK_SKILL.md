# Store Close Schedule Processing  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Aggregation workflow to deliver `store_totals` by unlocking source data through group expansions and dictionary attachment, then mapping and aggregating by period/store/reporting line.  

## Possible Strategies  
1. Validate dictionary attachment prerequisite (`dictionary_attached`) before unlocking source data.  
2. Expand store/period/account groups to expose `source_rows`.  
3. Map postings to reporting lines via `map_lines` after dictionary attachment.  
4. Aggregate results by period/store/reporting line using `aggregate`.  
5. Publish when `store_totals` is materialized.  

## Retrieved Lessons  
- **Prerequisite Validation**: Ensure `dictionary_attached` is present before unlocking `source_rows` or `mapped_rows` (group-expansion-and-prerequisite-validation).  
- **Group Expansion Order**: Expand store/period/account groups sequentially to unlock source data (dependency-r08-r08).  
- **Mapping Dependency**: `map_lines` requires `dictionary_attached` and `source_rows` (dependency-r08-r17).  
- **Dictionary Attachment Workflow**: Use `load_dictionary` as the sole step to produce `dictionary_attached` (dictionary-attachment-workflow).  

## Execution Checklist  
1. **Inspect** worksheet to confirm missing `dictionary_attached` and `source_rows`.  
2. **Load dictionary** via `load_dictionary` if `dictionary_attached` is absent.  
3. **Expand groups** in sequence:  
   - `expand_store` to unlock `source_rows`.  
   - `expand_period` and `expand_account` if required by deliverable.  
4. **Map lines** via `map_lines` to assign reporting lines to `source_rows`, producing `mapped_rows`.  
5. **Aggregate** using `aggregate` with grouping keys: period, store, reporting line.  
6. **Publish** when `store_totals` is available in `available_outputs`.  

## Cautions  
- Avoid redundant expansions (e.g., `expand_account` if `account_expanded` is already present).  
- Monitor work_units to prevent premature exhaustion during aggregation.  
- Verify all grouping keys (period, store, reporting line) are included in final `aggregate` call.  
- Do not apply `aggregate` before `mapped_rows` is available (voids candidate).  

Current observations and environment feedback always override this skill.