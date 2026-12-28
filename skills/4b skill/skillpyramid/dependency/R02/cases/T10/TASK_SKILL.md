# Prepare and Aggregate Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process the worksheet to generate store totals per period, store, and reporting line using available group expansions, mappings, and aggregation.

## Possible Strategies
1. **Expand Group Hierarchies**: Use `expand_period` and `expand_store` to materialize grouping metadata required for downstream tools.  
2. **Map Reporting Lines**: Apply `map_lines` to assign reporting lines using the preloaded `dictionary_attached` and `account_index`.  
3. **Aggregate Totals**: Use `aggregate` to produce `store_totals` from mapped rows and account indexes.  
4. **Publish Deliverable**: Submit the worksheet for delivery once `store_totals` are generated.

## Retrieved Lessons
- **Group Hierarchy Initialization**: Expand period and store groups to enable aggregation and mapping (via `expand_period`, `expand_store`).  
- **Mapping Lines**: Requires `account_index` (from `index_accounts`) and `account_expanded` (from `expand_account`) to generate `mapped_rows`.  
- **Aggregation Sequence**: `index_accounts` → `map_lines` → `aggregate` is critical for producing `store_totals` (validated in trajectory `R07`).  

## Execution Checklist
- **Expand Period Group**: Call `expand_period` to generate `period_expanded` (required for grouping).  
- **Expand Store Group**: Call `expand_store` to generate `store_expanded` (required for grouping).  
- **Map Reporting Lines**: Call `map_lines` to generate `mapped_rows` using `account_index` and `dictionary_attached`.  
- **Aggregate Totals**: Call `aggregate` to produce `store_totals` from `mapped_rows` and `account_index`.  
- **Publish Deliverable**: Use `publish` to submit the worksheet once `store_totals` are confirmed.  

## Cautions
- **Avoid Reapplication**: Do not reapply `expand_period`, `expand_store`, or `aggregate` if they’ve already been performed (voids the candidate).  
- **Prerequisite Checks**: Ensure `period_expanded`, `store_expanded`, and `mapped_rows` are present before calling `aggregate`.  
- **Single-Use Processing**: `aggregate` is single-use; reapplying it after voiding ends the order.  
- **Starting Stock**: `account_index` and `dictionary_attached` are preloaded, so `index_accounts` and `load_dictionary` are not required.  

Current observations and environment feedback always override this skill.