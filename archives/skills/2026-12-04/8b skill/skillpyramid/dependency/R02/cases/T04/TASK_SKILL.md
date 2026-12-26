# Generate Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `store_totals` by expanding the store group and aggregating the expanded data to meet the deliverable requirements of totals per period, store, and reporting line.

## Possible Strategies
1. Expand the store group to unlock detailed data (`store_expanded`).  
2. Use the `aggregate` tool to calculate totals for the requested grouping keys (period, store, reporting line).  
3. Publish the finalized worksheet containing `store_totals` as the deliverable.

## Retrieved Lessons
- **expand-group-to-expanded-output**: Directly expand the store group to generate `store_expanded` when no additional preprocessing is required.  
- **dependency-r02-r07**: Sequentially expand the store group and apply `aggregate` to produce `store_totals` without unnecessary steps.  
- **dependency-r02-r09**: Ensure the account dictionary is attached if mapping or aggregation depends on it, but this is not required for pure store totals.  

## Execution Checklist
- **Confirm Prerequisites**:  
  - `store_expanded` is missing from the worksheet (initially_missing_outputs includes it).  
  - Sufficient work units (7 available) to execute `expand_store` (1 unit), `aggregate` (1 unit), and `publish` (0 units).  
- **Expand Store Group**:  
  - Apply `expand_store` to generate `store_expanded`.  
- **Aggregate Totals**:  
  - Use `aggregate` to produce `store_totals` from `store_expanded`.  
- **Publish Deliverable**:  
  - Call `publish` to submit the worksheet with `store_totals` as the final output.  

## Cautions
- **Irreversible Failure**: If `store_expanded` is missing or the `expand_store` tool fails, the candidate is voided.  
- **Work Unit Limits**: Ensure no more than 2 work units are used (1 for `expand_store`, 1 for `aggregate`).  
- **No Extra Steps**: Avoid unnecessary expansions (e.g., `expand_period`, `expand_account`) or preprocessing (e.g., `load_dictionary`, `map_lines`) unless required by the deliverable.  

Current observations and environment feedback always override this skill.