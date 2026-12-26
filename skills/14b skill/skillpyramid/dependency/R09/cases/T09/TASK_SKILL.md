# Source Posting Registration Flow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Materialize worksheet keys (account, period, store) and deliver `source_rows` containing original postings with metadata when the deliverable explicitly requires raw source data.  

## Possible Strategies  
1. Expand the account group first to unlock `source_rows` (prerequisite for deliverable).  
2. Skip unnecessary expansions (e.g., `expand_store` or `expand_period`) if their outputs are already in `starting_stock`.  
3. Publish immediately after `source_rows` is available, avoiding downstream operations like `map_lines` or `aggregate` that may overwrite or modify it.  

## Retrieved Lessons  
- **group-expansion-for-key-materialization**: Expanding the account group (`expand_account`) is required to generate `source_rows`, which is explicitly demanded by the deliverable.  
- **dependency-r09-r08**: `source_rows` becomes available only after `expand_account` is executed and must be published before modifying it with additional steps.  
- **dependency-r09-r20**: Delayed publication after unnecessary operations (e.g., `map_lines`, `aggregate`) risks rejection; prioritize publishing immediately after `source_rows` is materialized.  

## Execution Checklist  
1. **Inspect** the worksheet to confirm `account_expanded` is missing from `available_outputs`.  
2. Apply `expand_account` to generate `account_expanded` (costs 1 work unit, 1 call).  
3. Verify `source_rows` appears in `available_outputs` after expansion.  
4. **Publish** immediately using the `publish` tool (costs 0 work units, 1 call).  
5. **Skip** `map_lines`, `aggregate`, or other transformations, as they are not required for the deliverable and risk overwriting `source_rows`.  

## Cautions  
- Work units are limited (3 available). Avoid redundant operations like `expand_store` or `expand_period` if their outputs are already in `starting_stock`.  
- Publication must occur **before** any downstream processing (e.g., `map_lines`, `aggregate`) to prevent `source_rows` from being modified or invalidated.  
- If `source_rows` is not available after `expand_account`, check if `account_index` is in `starting_stock` (required for `source_rows` generation).  

Current observations and environment feedback always override this skill.